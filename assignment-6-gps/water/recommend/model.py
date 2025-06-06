from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class RecommendationLog(db.Model):
    __tablename__ = 'recommendation_logs'

    id = db.Column(db.Integer, primary_key=True)
    weight = db.Column(db.Float, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    recommended_liters = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'weight': self.weight,
            'age': self.age,
            'gender': self.gender,
            'temperature': self.temperature,
            'humidity': self.humidity,
            'recommended_liters': self.recommended_liters
        }
