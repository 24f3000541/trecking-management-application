from application.database import db
from datetime import datetime

class User(db.Model):
    id=db.Column(db.Integer , primary_key=True)
    username=db.Column(db.String(80), unique=True, nullable=False)
    email=db.Column(db.String(120),unique=True, nullable=False)
    password=db.Column(db.String(200), nullable=False)
    phone=db.Column(db.String(20), nullable=True)
    role=db.Column(db.String(20), nullable=False, default="USER")
    is_active=db.Column(db.Boolean,default=True)
    created_at = db.Column(db.DateTime,default=datetime.now)
    managed_treks=db.relationship('Trek', backref='staff', lazy=True)
    bookings=db.relationship('Booking', backref='user', lazy=True)

class Trek(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    location=db.Column(db.String(100), nullable=False)
    difficulty=db.Column(db.String(20), nullable=False)
    duration=db.Column(db.String(50), nullable=False)
    available_slots=db.Column(db.Integer, nullable=False)
    assigned_staff_id=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    image=db.Column(db.String(200), nullable=True)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    total_slots = db.Column(db.Integer,nullable=False)
    status=db.Column(db.String(20), nullable=False, default="OPEN")
    start_date=db.Column(db.Date, nullable=False)
    end_date=db.Column(db.Date, nullable=False)
    bookings=db.relationship('Booking', backref='trek', lazy=True)

class Booking(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    user_id=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    trek_id=db.Column(db.Integer, db.ForeignKey('trek.id'), nullable=False)
    booking_date=db.Column(db.DateTime, nullable=False,default=datetime.now)
    participants=db.Column(db.Integer, default=1)
    total_amount=db.Column(db.Float, nullable=False)
    status=db.Column(db.String(20), nullable=False, default="BOOKED")
    payment_status=db.Column(db.String(20), nullable=False, default="PENDING")
    __table_args__ = (
    db.UniqueConstraint(
        "user_id",
        "trek_id",
        name="unique_booking"
    ),
)


