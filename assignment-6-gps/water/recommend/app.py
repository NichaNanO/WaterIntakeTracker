from flask import Flask, request, jsonify, Response
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import os
import time

app = Flask(__name__)
CORS(app)

# ตั้งค่าฐานข้อมูล SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///recommend.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Prometheus Metrics
recommend_request_count = Counter('recommend_requests_total', 'Total number of recommendation requests')
recommend_by_gender = Counter('recommend_by_gender_total', 'Number of recommendations by gender', ['gender'])
recommend_by_age_group = Counter('recommend_by_age_group_total', 'Number of recommendations by age group', ['age_group'])
recommend_duration = Histogram('recommend_duration_seconds', 'Time taken to generate recommendation')

# Model สำหรับเก็บคำแนะนำการดื่มน้ำ
class WaterRecommendation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    weight = db.Column(db.Float, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    recommended_liters = db.Column(db.Float, nullable=False)

def calculate_water_intake(weight, age, gender):
    base = 35
    if age < 18:
        base = 40
    elif age > 55:
        base = 30

    if gender.lower() == 'male':
        base += 2
    elif gender.lower() == 'female':
        base -= 2

    water_ml = weight * base
    water_l = round(water_ml / 1000, 2)
    return water_l

@app.route('/recommend', methods=['POST'], strict_slashes=False)
@recommend_duration.time()  # ใช้ histogram วัดเวลา
def recommend():
    recommend_request_count.inc()  # นับทุกครั้งที่ถูกเรียก
    data = request.get_json()
    required_fields = ['weight', 'age', 'gender']

    if not data or any(field not in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        weight = float(data['weight'])
        age = int(data['age'])
        gender = str(data['gender']).lower()
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid data type'}), 400

    # เก็บสถิติ gender และ age group
    recommend_by_gender.labels(gender=gender).inc()
    age_group = (
        'child' if age < 18 else
        'adult' if age <= 55 else
        'senior'
    )
    recommend_by_age_group.labels(age_group=age_group).inc()

    recommended = calculate_water_intake(weight, age, gender)

    try:
        record = WaterRecommendation(
            weight=weight,
            age=age,
            gender=gender,
            recommended_liters=recommended
        )
        db.session.add(record)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to save data: ' + str(e)}), 500

    return jsonify({'recommended_water_liters': recommended}), 201

@app.route('/recommend', methods=['GET'], strict_slashes=False)
def get_recommendations():
    records = WaterRecommendation.query.order_by(WaterRecommendation.id.desc()).all()
    results = []
    for r in records:
        results.append({
            'id': r.id,
            'weight': r.weight,
            'age': r.age,
            'gender': r.gender,
            'recommended_liters': r.recommended_liters
        })
    return jsonify(results), 200

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5002, debug=True)
