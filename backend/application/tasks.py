import csv
import io

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from html import escape

from flask import Flask
from flask_mail import Mail, Message

from application.celery_app import celery
from application.config import Config
from application.database import db
from application.models import Booking, Trek, User


# --------------------------------------------------
# COMMON CONFIGURATION
# --------------------------------------------------

def create_task_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    mail = Mail(app)

    return app, mail


def get_local_date():

    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).date()

@celery.task
def test_task():

    return "Celery is working!"


@celery.task
def daily_reminder():

    app, mail = create_task_app()

    sent_count = 0
    failed_count = 0

    with app.app_context():

        tomorrow = get_local_date() + timedelta(days=1)

        bookings = (
            Booking.query
            .join(Trek)
            .filter(
                Booking.status == "BOOKED",
                Trek.start_date == tomorrow
            )
            .all()
        )

        for booking in bookings:

            user = booking.user
            trek = booking.trek

            if not user or not user.email:
                failed_count += 1
                continue

            msg = Message(
                subject=f"Upcoming Trek Reminder - {trek.name}",
                recipients=[user.email]
            )

            msg.body = f"""
Hello {user.username},

This is a reminder about your upcoming trek!

Trek: {trek.name}
Location: {trek.location}

Start Date: {trek.start_date}
End Date: {trek.end_date}

Difficulty: {trek.difficulty}

Important Details:
{trek.description or "Please follow the instructions provided by the trek staff."}

Please arrive on time and carry the required
trekking equipment.

Thank you,
TrekMate
"""

            try:

                mail.send(msg)
                sent_count += 1

            except Exception:

                app.logger.exception(
                    f"Reminder failed for booking {booking.id}"
                )

                failed_count += 1

        print(
            f"Daily reminders completed. "
            f"Sent: {sent_count}, Failed: {failed_count}"
        )

    return {
        "sent": sent_count,
        "failed": failed_count
    }



@celery.task
def monthly_activity_report():

    app, mail = create_task_app()

    with app.app_context():

        today = get_local_date()

        # Previous complete calendar month
        first_day_current_month = today.replace(day=1)

        last_day_previous_month = (
            first_day_current_month - timedelta(days=1)
        )

        first_day_previous_month = (
            last_day_previous_month.replace(day=1)
        )

        # Find treks completed in the previous month
        completed_treks = (
            Trek.query
            .filter(
                Trek.status == "COMPLETED",
                Trek.end_date >= first_day_previous_month,
                Trek.end_date <= last_day_previous_month
            )
            .all()
        )

        number_of_treks = len(completed_treks)

        total_participants = 0
        unique_users = set()

        popular_treks = []

        active_booking_statuses = (
            "BOOKED",
            "COMPLETED"
        )

        for trek in completed_treks:

            valid_bookings = [
                booking
                for booking in trek.bookings
                if booking.status in active_booking_statuses
            ]

            trek_participants = sum(
                max(int(booking.participants or 1), 1)
                for booking in valid_bookings
            )

            total_participants += trek_participants

            for booking in valid_bookings:
                unique_users.add(booking.user_id)

            popular_treks.append({
                "name": trek.name,
                "participants": trek_participants
            })

        # Sort by number of participants
        popular_treks.sort(
            key=lambda x: x["participants"],
            reverse=True
        )

        popular_treks = popular_treks[:5]

        number_of_unique_users = len(unique_users)

        # Find Admin email dynamically
        admin = User.query.filter_by(
            role="ADMIN"
        ).first()

        if not admin or not admin.email:

            app.logger.error(
                "Monthly report could not be sent: Admin not found."
            )

            return {
                "status": "failed",
                "reason": "Admin email not found"
            }

        # HTML report
        html = f"""
        <html>
        <body>

            <h1>TrekMate Monthly Activity Report</h1>

            <h3>
                Reporting Period:
                {first_day_previous_month}
                to
                {last_day_previous_month}
            </h3>

            <h2>Summary</h2>

            <p>
                <strong>Number of treks conducted:</strong>
                {number_of_treks}
            </p>

            <p>
                <strong>Total participants:</strong>
                {total_participants}
            </p>

            <p>
                <strong>Unique registered users:</strong>
                {number_of_unique_users}
            </p>

            <h2>Popular Treks</h2>

            <table border="1" cellpadding="8">

                <tr>
                    <th>Trek</th>
                    <th>Participants</th>
                </tr>
        """

        for trek in popular_treks:

            safe_name = escape(str(trek["name"]))

            html += f"""
                <tr>
                    <td>{safe_name}</td>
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
            recipients=[admin.email],
            html=html
        )

        mail.send(msg)

        print("Monthly activity report sent successfully.")

        return {
            "status": "sent",
            "treks": number_of_treks,
            "participants": total_participants
        }


@celery.task
def export_booking_history(user_id):

    app, mail = create_task_app()

    with app.app_context():

        # Find the user
        user = db.session.get(User, user_id)

        if not user:

            return {
                "status": "failed",
                "reason": "User not found"
            }

        if not user.email:

            return {
                "status": "failed",
                "reason": "User email not found"
            }

        # Fetch complete booking history
        bookings = (
            Booking.query
            .filter_by(user_id=user_id)
            .order_by(Booking.booking_date.asc())
            .all()
        )

        # Create CSV in memory
        output = io.StringIO(newline="")

        writer = csv.writer(output)

        writer.writerow([
            "User ID",
            "Trek Name",
            "Location",
            "Booking Status",
            "Booking Date",
            "Start Date",
            "End Date"
        ])

        for booking in bookings:

            trek = booking.trek

            if not trek:
                continue

            writer.writerow([
                user.id,
                trek.name,
                trek.location,
                booking.status,
                booking.booking_date.isoformat()
                    if booking.booking_date else "",
                trek.start_date.isoformat()
                    if trek.start_date else "",
                trek.end_date.isoformat()
                    if trek.end_date else ""
            ])

        # Convert CSV to bytes
        csv_data = output.getvalue().encode("utf-8-sig")

        output.close()

        filename = (
            f"booking_history_{user_id}_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        # Send CSV through email
        msg = Message(
            subject="TrekMate - Booking History Export",
            recipients=[user.email],
            body=(
                "Hello "
                f"{user.username},\n\n"
                "Your trekking history CSV has been generated "
                "successfully.\n\n"
                "Please find your booking history attached.\n\n"
                "Regards,\nTrekMate"
            )
        )

        msg.attach(
            filename,
            "text/csv",
            csv_data
        )

        mail.send(msg)

        print(
            f"CSV export completed for user {user_id}"
        )

        return {
            "status": "sent",
            "filename": filename,
            "rows": len(bookings)
        }