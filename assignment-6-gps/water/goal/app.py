from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os
from flask import Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
CORS(app)

# Config DB (SQLite or use env)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///goal.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

# Goal Model
class Goal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(100), unique=True, nullable=False)
    target_ml = db.Column(db.Integer, nullable=False)
    
    
@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)



# POST /api/goal - เพิ่มหรืออัปเดตเป้าหมาย
@app.route("/goal/up/", methods=["POST"])
def set_goal():
    try:
        body = request.json
        user = body["user"]
        target_ml = body["target_ml"]
    except KeyError:
        return jsonify({"error": "Missing required fields"}), 400

    goal = Goal.query.filter_by(user=user).first()
    if goal:
        goal.target_ml = target_ml
    else:
        goal = Goal(user=user, target_ml=target_ml)
        db.session.add(goal)

    db.session.commit()
    return jsonify({"status": "added"}), 200

# GET /api/goal?user=username - ดึงเป้าหมาย
@app.route("/goal/", methods=["GET"])
def get_goal():
    user = request.args.get("user")
    if not user:
        return jsonify({"error": "user is required"}), 400

    goal = Goal.query.filter_by(user=user).first()
    if not goal:
        return jsonify([]), 200  # ไม่เจอข้อมูล ส่ง array ว่าง

    result = [{
        "target_ml": goal.target_ml,
        "user": goal.user
    }]
    return jsonify(result), 200


# Main
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5001)
