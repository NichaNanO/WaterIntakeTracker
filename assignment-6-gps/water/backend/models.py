from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class DrinkEntry(db.Model):
    __tablename__ = 'drink_log'

    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(50), nullable=False)
    date = db.Column(db.String(10), nullable=False)  # format: YYYY-MM-DD
    amount_ml = db.Column(db.Integer, nullable=False)
