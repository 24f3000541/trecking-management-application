from application.celery_app import celery
from flask import Flask
from application.config import Config
from flask_mail import Mail, Message
from application.database import db
from application.models import Booking, Trek,User
from datetime import date, timedelta
import os
import csv

@celery.task
def test_task():
    return "Celery is working!"

@celery.task
def daily_reminder():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    mail = Mail(app)

    with app.app_context():
        tomorrow = date.today() + timedelta(days=1)
        bookings = Booking.query.join(Trek).filter(
            Booking.status == "BOOKED",
            Trek.start_date == tomorrow
        ).all()
        for booking in bookings:
            user = booking.user
            trek = booking.trek
            msg = Message(
                subject=f"Upcoming Trek Reminder - {trek.name}",
                recipients=[user.email]
            )
            msg.body = f"""
Hello {user.username},

This is a reminder that you have an upcoming trek.

Trek: {trek.name}
Location: {trek.location}
Start Date: {trek.start_date}
End Date: {trek.end_date}
Difficulty: {trek.difficulty}

Please arrive on time and carry the required trekking equipment.

Thank you,
TrekMate
"""

            mail.send(msg)

        print(f"Daily reminder completed. {len(bookings)} reminders sent.")


@celery.task
def monthly_activity_report():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    mail = Mail(app)

    with app.app_context():

        # Treks that were completed this month
        today = date.today()
        first_day = today.replace(day=1)

        completed_treks = Trek.query.filter(
            Trek.status == "COMPLETED",
            Trek.end_date >= first_day,
            Trek.end_date <= today
        ).all()

        number_of_treks = len(completed_treks)

        # Users who participated in those treks
        users_participated = set()

        for trek in completed_treks:
            for booking in trek.bookings:
                if booking.status == "BOOKED":
                    users_participated.add(booking.user_id)

        number_of_users = len(users_participated)

        # Popular treks
        popular_treks = []

        for trek in completed_treks:
            participant_count = sum(
                booking.participants
                for booking in trek.bookings
                if booking.status == "BOOKED"
            )

            popular_treks.append({
                "name": trek.name,
                "participants": participant_count
            })

        popular_treks.sort(
            key=lambda x: x["participants"],
            reverse=True
        )

        popular_treks = popular_treks[:5]

        # HTML report
        html = f"""
        <html>
        <body>
            <h1>TrekMate Monthly Activity Report</h1>

            <h2>Summary</h2>

            <p>
                <strong>Number of treks conducted:</strong>
                {number_of_treks}
            </p>

            <p>
                <strong>Number of users participated:</strong>
                {number_of_users}
            </p>

            <h2>Popular Treks</h2>

            <table border="1" cellpadding="8">
                <tr>
                    <th>Trek</th>
                    <th>Participants</th>
                </tr>
        """

        for trek in popular_treks:
            html += f"""
                <tr>
                    <td>{trek["name"]}</td>
                    <td>{trek["participants"]}</td>
                </tr>
            """

        html += """
            </table>

            <br>

            <p>
                Regards,<br>
                TrekMate
            </p>

        </body>
        </html>
        """

        msg = Message(
            subject="TrekMate Monthly Activity Report",
            recipients=["admin@trekmate.com"],
            html=html
        )

        mail.send(msg)

        print("Monthly activity report sent successfully.")

@celery.task
def export_booking_history(user_id):
    app=Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    mail=Mail(app)
    with app.app_context():
        user=User.query.get(user_id)
        if not user:
            print("user not found")
            return
        bookings=Booking.query.filter_by(user_id==user_id).all()
        filename = f"booking_history_{user_id}.csv"
        filepath = os.path.join("/tmp",filename)
        with open(filepath,"w",newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "User ID",
                "Trek Name",
                "Location",
                "Booking Status",
                "Start Date",
                "End Date"
            ])
            
            for booking in bookings:
                writer.writerow([
                    user.id,
                    booking.trek.name,
                    booking.trek.location,
                    booking.status,
                    booking.trek.start_date,
                    booking.trek.end_date
                ])
        msg = Message(
            subject="Trekmate - Booking History Export",
            recipients=[user.email],
            body="Your trekking history CSV has been generated succesfully"
        )

        with open(filepath,"rb") as file:
            msg.attach(
                filename,
                "text/csv",
                file.read()
            )
        mail.send(msg)
        os.remove(filepath)
        print(f"CSV export completed for user {user_id}")

