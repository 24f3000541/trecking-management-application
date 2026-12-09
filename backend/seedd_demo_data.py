
from flask import Flask
from werkzeug.security import generate_password_hash
from datetime import date

from application.config import Config
from application.database import db
from application.models import User, Trek


# ---------------------------------------
# INITIALIZE FLASK AND DATABASE
# ---------------------------------------

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


# ---------------------------------------
# DEMO CONFIGURATION
# ---------------------------------------

DEMO_PASSWORD = "12345"

# Hash once and use the hash for all demo accounts
PASSWORD_HASH = generate_password_hash(DEMO_PASSWORD)


# ---------------------------------------
# CREATE USERS AND STAFF
# ---------------------------------------

def create_demo_user(username, email, role, phone):
    user = User.query.filter_by(username=username).first()

    if user is None:
        user = User(username=username)

    user.username = username
    user.email = email
    user.password = PASSWORD_HASH
    user.phone = phone
    user.role = role
    user.is_active = True

    db.session.add(user)

    return user


# ---------------------------------------
# CREATE TREKS
# ---------------------------------------

def create_demo_trek(data):
    trek = Trek.query.filter_by(name=data["name"]).first()

    if trek is None:
        trek = Trek()

    trek.name = data["name"]
    trek.location = data["location"]
    trek.difficulty = data["difficulty"]
    trek.duration = data["duration"]
    trek.available_slots = data["available_slots"]
    trek.assigned_staff_id = data["assigned_staff_id"]
    trek.image = None
    trek.price = data["price"]
    trek.description = data["description"]
    trek.total_slots = data["total_slots"]
    trek.status = data["status"]
    trek.start_date = data["start_date"]
    trek.end_date = data["end_date"]

    db.session.add(trek)

    return trek


# ---------------------------------------
# MAIN SEED FUNCTION
# ---------------------------------------

def seed_database():

    with app.app_context():

        try:

            print("\nCreating demo users...\n")

            # Create 30 users
            for i in range(1, 31):

                username = f"demo_user_{i:02d}"
                email = f"{username}@trekmate.test"
                phone = f"91980000{i:04d}"

                create_demo_user(
                    username=username,
                    email=email,
                    role="USER",
                    phone=phone
                )

            # Create 5 staff members
            staff_members = []

            for i in range(1, 6):

                username = f"demo_staff_{i:02d}"
                email = f"{username}@trekmate.test"
                phone = f"91990000{i:04d}"

                staff = create_demo_user(
                    username=username,
                    email=email,
                    role="STAFF",
                    phone=phone
                )

                staff_members.append(staff)

            # Flush so new users receive database IDs
            db.session.flush()

            print("30 users and 5 staff members prepared.")

            # ---------------------------------------
            # TREK DATA
            # ---------------------------------------

            trek_data = [

                {
                    "name": "DEMO - Kedarkantha Summit",
                    "location": "Uttarakhand",
                    "difficulty": "Moderate",
                    "duration": "4 Days / 3 Nights",
                    "available_slots": 20,
                    "total_slots": 20,
                    "price": 6500,
                    "description": "Experience the beautiful winter summit trek of Kedarkantha.",
                    "start_date": date(2026, 12, 5),
                    "end_date": date(2026, 12, 8),
                    "status": "OPEN",
                    "staff_index": 0
                },

                {
                    "name": "DEMO - Triund Trek",
                    "location": "Himachal Pradesh",
                    "difficulty": "Easy",
                    "duration": "2 Days / 1 Night",
                    "available_slots": 25,
                    "total_slots": 25,
                    "price": 3200,
                    "description": "A scenic trek offering beautiful views of the Dhauladhar range.",
                    "start_date": date(2026, 12, 12),
                    "end_date": date(2026, 12, 13),
                    "status": "OPEN",
                    "staff_index": 1
                },

                {
                    "name": "DEMO - Kudremukh Trek",
                    "location": "Karnataka",
                    "difficulty": "Moderate",
                    "duration": "2 Days / 1 Night",
                    "available_slots": 18,
                    "total_slots": 18,
                    "price": 4500,
                    "description": "Explore the rolling green grasslands of Kudremukh.",
                    "start_date": date(2026, 12, 19),
                    "end_date": date(2026, 12, 20),
                    "status": "OPEN",
                    "staff_index": 2
                },

                {
                    "name": "DEMO - Tadiandamol Trek",
                    "location": "Coorg, Karnataka",
                    "difficulty": "Moderate",
                    "duration": "2 Days / 1 Night",
                    "available_slots": 15,
                    "total_slots": 15,
                    "price": 3800,
                    "description": "Discover the highest peak in Coorg through lush forest trails.",
                    "start_date": date(2027, 1, 2),
                    "end_date": date(2027, 1, 3),
                    "status": "OPEN",
                    "staff_index": 3
                },

                {
                    "name": "DEMO - Rajmachi Fort Trek",
                    "location": "Maharashtra",
                    "difficulty": "Easy",
                    "duration": "2 Days / 1 Night",
                    "available_slots": 25,
                    "total_slots": 25,
                    "price": 2800,
                    "description": "Explore the historic Rajmachi Fort and its scenic trails.",
                    "start_date": date(2027, 1, 9),
                    "end_date": date(2027, 1, 10),
                    "status": "OPEN",
                    "staff_index": 4
                },

                {
                    "name": "DEMO - Harishchandragad Trek",
                    "location": "Maharashtra",
                    "difficulty": "Hard",
                    "duration": "2 Days / 1 Night",
                    "available_slots": 16,
                    "total_slots": 16,
                    "price": 4200,
                    "description": "A challenging trek featuring the famous Konkan Kada cliff.",
                    "start_date": date(2027, 1, 16),
                    "end_date": date(2027, 1, 17),
                    "status": "OPEN",
                    "staff_index": 0
                },

                {
                    "name": "DEMO - Goechala Base Trek",
                    "location": "Sikkim",
                    "difficulty": "Hard",
                    "duration": "8 Days / 7 Nights",
                    "available_slots": 12,
                    "total_slots": 12,
                    "price": 18500,
                    "description": "A high-altitude Himalayan adventure with views of Kanchenjunga.",
                    "start_date": date(2027, 2, 12),
                    "end_date": date(2027, 2, 19),
                    "status": "CLOSED",
                    "staff_index": 1
                }
            ]

            print("\nCreating demo treks...\n")

            for data in trek_data:

                staff = staff_members[data["staff_index"]]

                data["assigned_staff_id"] = staff.id

                create_demo_trek(data)

            # ---------------------------------------
            # COMMIT ALL RECORDS
            # ---------------------------------------

            db.session.commit()

            print("\n===================================")
            print("DEMO DATA CREATED SUCCESSFULLY!")
            print("===================================")

            print("\nUSER ACCOUNTS")

            for i in range(1, 31):
                username = f"demo_user_{i:02d}"
                print(
                    f"{username} | "
                    f"{username}@trekmate.test | "
                    f"{DEMO_PASSWORD}"
                )

            print("\nSTAFF ACCOUNTS")

            for i in range(1, 6):
                username = f"demo_staff_{i:02d}"
                print(
                    f"{username} | "
                    f"{username}@trekmate.test | "
                    f"{DEMO_PASSWORD}"
                )

            print("\nTotal demo users: 30")
            print("Total demo staff: 5")
            print("Total demo treks: 7")

            print("\nAll passwords: 12345")

        except Exception as error:

            db.session.rollback()

            print("\nERROR CREATING DEMO DATA:")
            print(error)

            raise


if __name__ == "__main__":
    seed_database()

