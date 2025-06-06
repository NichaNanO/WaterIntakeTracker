from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from models import db, DrinkEntry
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Counter, Summary, Gauge, Histogram
import os
from sqlalchemy import func
from datetime import datetime, date
import requests

app = Flask(__name__)
CORS(app)

# config PostgreSQL (ใช้ env ถ้ามี ไม่งั้น fallback เป็น SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    'DATABASE_URL',
    'sqlite:///drink.db'  # fallback local dev
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

daily_water_total = Gauge('daily_water_intake_ml_v2', 'Total water intake (ml) per day', ['date'])
daily_goal_progress = Gauge('daily_water_goal_percent', 'Percent of daily goal achieved', ['date'])
water_add_counter = Counter('water_added_total_ml', 'Total amount of water added (ml)')
water_subtract_counter = Counter('water_subtracted_total_ml', 'Total amount of water subtracted (ml)')
water_amount_histogram = Histogram('water_amount_ml_histogram', 'Histogram of water amounts', buckets=[50,100,200,300,400,500,1000])
water_by_hour_counter = Counter('water_by_hour_total', 'Number of drinks by hour', ['hour'])
water_entries_per_day = Counter('water_entries_total', 'Number of drink entries per day', ['date'])
water_add_duration = Summary('water_add_duration_seconds', 'Duration of drink entry insert')

@app.before_request
def update_metrics():
    today_str = str(date.today())
    total_today = db.session.query(func.sum(DrinkEntry.amount_ml))\
                            .filter(DrinkEntry.date == today_str)\
                            .scalar() or 0
    daily_water_total.labels(date=today_str).set(total_today)

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

# Route for adding drink entry
@app.route("/api/drink", methods=["POST"])
def add_drink():
    body = request.json
    amount = body["amount_ml"]
    date_str = body["date"]
    user = body["user"]

    entry = DrinkEntry(
        user=user,
        date=date_str,
        amount_ml=amount
    )
    db.session.add(entry)
    db.session.commit()

    # --- update metrics ---
    water_add_counter.inc(amount)
    water_amount_histogram.observe(amount)

    now = datetime.now()
    water_by_hour_counter.labels(hour=str(now.hour)).inc()
    water_entries_per_day.labels(date=date_str).inc()

    # Calculate % goal (จาก goal service)
    total_today = db.session.query(func.sum(DrinkEntry.amount_ml))\
                            .filter_by(date=date_str).scalar() or 0
    try:
        goal_res = requests.get("http://goal:5001/goal", params={"user": user})
        goal_data = goal_res.json()

        if goal_data and isinstance(goal_data, list):
            goal = goal_data[0].get("target_ml", 2000)
        else:
            goal = 2000
    except Exception:
        goal = 2000  # fallback ถ้า goal service ล่ม

    percent = min((total_today / goal) * 100, 100)
    daily_goal_progress.labels(date=date_str).set(percent)

    return jsonify({"status": "added"}), 200

# Route for retrieving drink history
@app.route("/api/history/", methods=["GET"])
def get_history():
    user = request.args.get("user")
    entries = DrinkEntry.query.filter_by(user=user).all()
    return jsonify([{
        "date": e.date,
        "amount_ml": e.amount_ml
    } for e in entries]), 200

@app.route("/api/drink", methods=["PUT"])
def subtract_drink():
    body = request.json
    user = body["user"]
    date = body["date"]
    amount_to_subtract = body["amount_ml"]

    entries = DrinkEntry.query.filter_by(user=user, date=date).order_by(DrinkEntry.id.asc()).all()

    if not entries:
        return jsonify({"status": "no_entry", "message": "ไม่พบรายการน้ำของวันนี้"}), 200

    total_ml = sum(entry.amount_ml for entry in entries)

    if total_ml < amount_to_subtract:
        return jsonify({
            "status": "exceed", 
            "message": "ปริมาณที่ต้องการลดมากกว่าปริมาณที่บันทึกไว้"
        }), 200

    remaining_to_subtract = amount_to_subtract

    for entry in entries:
        if remaining_to_subtract == 0:
            break
        if entry.amount_ml <= remaining_to_subtract:
            remaining_to_subtract -= entry.amount_ml
            water_subtract_counter.inc(entry.amount_ml)
            entry.amount_ml = 0
        else:
            water_subtract_counter.inc(remaining_to_subtract)
            entry.amount_ml -= remaining_to_subtract
            remaining_to_subtract = 0

    db.session.commit()
    return jsonify({"status": "success", "message": "ลดปริมาณน้ำเรียบร้อยแล้ว"}), 200

@app.route("/api/reset_today", methods=["DELETE"])
def reset_today():
    body = request.json
    user = body["user"]
    today = body["date"]

    entries = DrinkEntry.query.filter_by(user=user, date=today).all()

    if entries:
        total_ml_deleted = sum(entry.amount_ml for entry in entries)
        count_deleted = len(entries)

        # ลบจากฐานข้อมูล
        for entry in entries:
            db.session.delete(entry)
        db.session.commit()

        # ✅ แก้ตรงนี้ให้ใช้ label
        daily_water_total.labels(date=today).set(0)
        daily_goal_progress.labels(date=today).set(0)
        water_entries_per_day.labels(date=today).dec(count_deleted)
        water_add_counter.dec(total_ml_deleted)

        return jsonify({"status": "reset today successful"}), 200
    else:
        return jsonify({"status": "no entries found for today"}), 404

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000)
    