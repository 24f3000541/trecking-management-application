from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

from application.database import db
from application.models import User,Trek,Booking
from flask_jwt_extended import (create_access_token, create_refresh_token, jwt_required, get_jwt_identity,get_jwt)
from functools import wraps
from datetime import datetime
from sqlalchemy import or_
from sqlalchemy import func
from application.tasks import export_booking_history
from sqlalchemy import cast,String
import json
import redis
import math
from datetime import date
STAFF_DASHBOARD_BOOKING_STATUSES = ('BOOKED', 'CONFIRMED')
PARTICIPANT_ACTIVE_STATUSES = ('BOOKED', 'CONFIRMED')
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=1,
    decode_responses=True
)

app = None

def admin_required(func):
    @wraps(func)
    @jwt_required()
    def wrapper(*args, **kwargs):
        claims=get_jwt()
        if claims.get('role')!='ADMIN':
            return jsonify({'message':"Admin access required"}),403
        return func(*args,**kwargs)
    return wrapper

def staff_required(func):
    @wraps(func)
    @jwt_required()
    def wrapper(*args,**kwargs):
        claims=get_jwt()
        if claims.get('role') not in ['ADMIN','STAFF']:
            return jsonify({'message':'Staff acccess required'}),403
        return func(*args,**kwargs)
    return wrapper

def user_required(func):
    @wraps(func)
    @jwt_required()
    def wrapper(*args,**kwargs):
        claims=get_jwt()
        if claims.get('role') not in ['USER','ADMIN']:
            return jsonify({'message':'User access required'}),403
        return func(*args,**kwargs)
    return wrapper

def _get_participant_management_staff():

    identity = get_jwt_identity()

    try:
        staff_id = int(identity)
    except (TypeError, ValueError):
        return None

    staff = db.session.get(User, staff_id)

    if (
        staff is None
        or str(staff.role).upper() != 'STAFF'
        or not bool(staff.is_active)
    ):
        return None

    return staff


def register_routes(app):
    @app.route('/register',methods=['POST'])
    def register():
        data=request.get_json()
        username=data.get('username')
        email=data.get('email')
        password=data.get('password')
        phone=data.get('phone')

        if not username or not email or not password:
            return jsonify({"message":"Username, email and password are required"}),400
        
        if User.query.filter_by(username=username).first() or User.query.filter_by(email=email).first():
            return jsonify({"message":"Username or email already exists"}),409
        user=User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            phone=phone
        )
        db.session.add(user)
        db.session.commit()
        return jsonify({"message":"User registered successfully"}),201
    
    @app.route('/login',methods=['POST'])
    def login():
        data=request.get_json()
        email=data.get('email')
        password=data.get('password')
        if not email or not password:
            return jsonify({"message":"Email and password are required"}),400
        user=User.query.filter_by(email=email).first()
        if not user:
            return jsonify({"message":"Invalid email or password"}),404
        if not check_password_hash(user.password,password):
            return jsonify({"message":"Incorrect password"}),401
        if not user.is_active:
            return jsonify({"message":"User account is inactive"}),403
        access_token=create_access_token(identity=str(user.id),additional_claims={"role":user.role})
        if not user.is_active:
            return jsonify({
            'message': 'Your account has been deactivated. Please contact the administrator.'
        }), 403


        return jsonify({"message":"Login successful",
                        "access_token":access_token,
                       "user":{
                            "username":user.username,
                            "email":user.email,
                            "phone":user.phone,
                            "role":user.role,
                            "is_active":user.is_active
                       }
                    }),200
    
    @app.route('/profile',methods=['GET'])
    @jwt_required()
    def profile():
        user_id=int(get_jwt_identity())
        user=User.query.get(user_id)
        if not user:
            return jsonify({
                "message":"User not found"
            }),404
        return jsonify({
            "username":user.username,
            "email":user.email,
            "phone":user.phone,
            "role":user.role,
        }),200

    @app.route('/admin/dashboard',methods=['GET'])
    @admin_required
    def admin_dashboard():
       user_id=int(get_jwt_identity())
       total_users=User.query.filter(User.role=='USER').count()
       total_staff=User.query.filter(User.role=='STAFF').count()
       total_treks=Trek.query.count()
       total_bookings=Booking.query.count()
       return jsonify({
            "stats":{
               "total_users":total_users,
                "total_staff":total_staff, 
                "total_treks":total_treks,
                "total_bookings":total_bookings
           }
       }),200


    @app.route('/admin/treks', methods=['GET', 'POST'])
    @admin_required
    def admin_treks():
        if request.method == 'GET':

            treks = Trek.query.order_by(Trek.id.desc()).all()

            return jsonify({
                "treks": [
                    {
                        "id": trek.id,
                        "name": trek.name,
                        "location": trek.location,
                        "difficulty": trek.difficulty,
                        "duration": trek.duration,
                        "available_slots": trek.available_slots,
                        "total_slots": trek.total_slots,
                        "price": trek.price,
                        "image": trek.image,
                        "description": trek.description,
                        "assigned_staff_id": trek.assigned_staff_id,
                        "status": trek.status,
                        "start_date": trek.start_date.isoformat(),
                        "end_date": trek.end_date.isoformat()
                    }
                    for trek in treks
                ]
            }), 200

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "message": "Invalid request data."
            }), 400

        # Read and validate text fields
        name = data.get('name')
        location = data.get('location')
        difficulty = data.get('difficulty')

        if not isinstance(name, str) or not name.strip():
            return jsonify({
                "message": "Trek name is required."
            }), 400

        if not isinstance(location, str) or not location.strip():
            return jsonify({
                "message": "Trek location is required."
            }), 400

        if not isinstance(difficulty, str) or not difficulty.strip():
            return jsonify({
                "message": "Please select a trek difficulty."
            }), 400

        name = name.strip()
        location = location.strip()
        difficulty = difficulty.strip().title()

        if len(name) > 100 or len(location) > 100:
            return jsonify({
                "message": "Trek name and location must not exceed 100 characters."
            }), 400

        if difficulty not in ["Easy", "Moderate", "Hard"]:
            return jsonify({
                "message": "Difficulty must be Easy, Moderate, or Hard."
            }), 400

        # Convert numeric fields into valid numbers
        def positive_integer(value):
            if isinstance(value, bool) or value is None:
                return None

            try:
                number = float(value)

                if math.isfinite(number) and number.is_integer() and number >= 1:
                    return int(number)

            except (TypeError, ValueError):
                pass

            return None

        duration_days = positive_integer(data.get('duration'))
        available_slots = positive_integer(data.get('available_slots'))
        total_slots = positive_integer(data.get('total_slots'))

        if duration_days is None:
            return jsonify({
                "message": "Duration must be a positive whole number of days."
            }), 400

        if total_slots is None:
            return jsonify({
                "message": "Total slots must be a positive whole number."
            }), 400

        if available_slots is None:
            return jsonify({
                "message": "Available slots must be a positive whole number."
            }), 400

        if available_slots > total_slots:
            return jsonify({
                "message": "Available slots cannot exceed total slots."
            }), 400

        # Validate price
        raw_price = data.get('price')

        if isinstance(raw_price, bool) or raw_price is None:
            return jsonify({
                "message": "A valid price is required."
            }), 400

        try:
            price = float(raw_price)

            if not math.isfinite(price) or price < 0:
                raise ValueError

        except (TypeError, ValueError):
            return jsonify({
                "message": "Price must be a valid non-negative amount."
            }), 400

        # Validate optional fields
        image = data.get('image') or None
        description = data.get('description') or None

        if image is not None:
            if not isinstance(image, str) or len(image) > 200:
                return jsonify({
                    "message": "Image URL or path must not exceed 200 characters."
                }), 400

            image = image.strip() or None

        if description is not None:
            if not isinstance(description, str):
                return jsonify({
                    "message": "Description must be text."
                }), 400

            description = description.strip() or None

        # Validate dates
        try:
            start_date = date.fromisoformat(data.get("start_date", ""))
            end_date = date.fromisoformat(data.get("end_date", ""))

        except (TypeError, ValueError):
            return jsonify({
                "message": "Enter valid start and end dates."
            }), 400

        if end_date < start_date:
            return jsonify({
                "message": "End date cannot be before the start date."
            }), 400

        # Create the trek using the Trek model
        new_trek = Trek(
            name=name,
            location=location,
            difficulty=difficulty,
            duration=f"{duration_days} {'day' if duration_days == 1 else 'days'}",
            available_slots=available_slots,
            total_slots=total_slots,
            price=price,
            image=image,
            description=description,
            assigned_staff_id=None,
            status="OPEN",
            start_date=start_date,
            end_date=end_date
        )

        # Save to database
        try:
            db.session.add(new_trek)
            db.session.commit()

            return jsonify({
                "message": "Trek created successfully.",
                "trek": {
                    "id": new_trek.id,
                    "name": new_trek.name,
                    "location": new_trek.location,
                    "difficulty": new_trek.difficulty,
                    "duration": new_trek.duration,
                    "available_slots": new_trek.available_slots,
                    "total_slots": new_trek.total_slots,
                    "price": new_trek.price,
                    "image": new_trek.image,
                    "description": new_trek.description,
                    "assigned_staff_id": new_trek.assigned_staff_id,
                    "status": new_trek.status,
                    "start_date": new_trek.start_date.isoformat(),
                    "end_date": new_trek.end_date.isoformat()
                }
            }), 201

        except Exception:
            db.session.rollback()
            app.logger.exception("Failed to create trek")

            return jsonify({
                "message": "Could not create the trek. Please check the backend logs."
            }), 500
            
    @app.route('/admin/treks/<int:trek_id>', methods=['PUT', 'DELETE'])
    @admin_required
    def admin_trek_detail(trek_id):

        trek = Trek.query.filter_by(id=trek_id).first()

        if not trek:
            return jsonify({
                "message": "Trek not found."
            }), 404
        if request.method == 'DELETE':

            # Preserve trekking and booking history.
            if trek.bookings:
                return jsonify({
                    "message": (
                        "This trek has booking history and cannot be "
                        "deleted. You can close the trek instead."
                    )
                }), 409

            try:
                db.session.delete(trek)
                db.session.commit()

                return jsonify({
                    "message": "Trek deleted successfully."
                }), 200

            except Exception:
                db.session.rollback()
                app.logger.exception("Failed to delete trek")

                return jsonify({
                    "message": "Could not delete the trek."
                }), 500

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "message": "Invalid request data."
            }), 400

        # Validate trek name
        name = data.get('name')

        if not isinstance(name, str) or not name.strip():
            return jsonify({
                "message": "Trek name is required."
            }), 400

        name = name.strip()

        if len(name) > 100:
            return jsonify({
                "message": "Trek name must not exceed 100 characters."
            }), 400

        # Validate location
        location = data.get('location')

        if not isinstance(location, str) or not location.strip():
            return jsonify({
                "message": "Trek location is required."
            }), 400

        location = location.strip()

        if len(location) > 100:
            return jsonify({
                "message": "Location must not exceed 100 characters."
            }), 400

        # Validate difficulty
        difficulty = data.get('difficulty')

        if not isinstance(difficulty, str):
            return jsonify({
                "message": "Please select a valid difficulty."
            }), 400

        difficulty = difficulty.strip().title()

        if difficulty not in ['Easy', 'Moderate', 'Hard']:
            return jsonify({
                "message": "Difficulty must be Easy, Moderate, or Hard."
            }), 400

        # Validate positive whole-number fields
        def positive_integer(value):
            if isinstance(value, bool) or value is None:
                return None

            try:
                number = float(value)

                if (
                    math.isfinite(number)
                    and number.is_integer()
                    and number >= 1
                ):
                    return int(number)

            except (TypeError, ValueError):
                pass

            return None

        duration_days = positive_integer(data.get('duration'))
        total_slots = positive_integer(data.get('total_slots'))
        available_slots = positive_integer(data.get('available_slots'))

        if duration_days is None:
            return jsonify({
                "message": "Duration must be a positive whole number of days."
            }), 400

        if total_slots is None:
            return jsonify({
                "message": "Total slots must be a positive whole number."
            }), 400

        if available_slots is None:
            return jsonify({
                "message": "Available slots must be a positive whole number."
            }), 400

        if available_slots > total_slots:
            return jsonify({
                "message": "Available slots cannot exceed total slots."
            }), 400

        # Do not reduce capacity below the number of active bookings.
        active_bookings = sum(
            1
            for booking in trek.bookings
            if str(booking.status or '').strip().lower() == 'booked'
        )

        if total_slots < active_bookings:
            return jsonify({
                "message": (
                    f"There are already {active_bookings} active bookings. "
                    "Total slots cannot be lower than this."
                )
            }), 400

        if available_slots > total_slots - active_bookings:
            return jsonify({
                "message": (
                    "Available slots exceed the remaining capacity "
                    "after accounting for existing bookings."
                )
            }), 400

        # Validate price
        raw_price = data.get('price')

        if isinstance(raw_price, bool) or raw_price is None:
            return jsonify({
                "message": "A valid price is required."
            }), 400

        try:
            price = float(raw_price)

            if not math.isfinite(price) or price < 0:
                raise ValueError

        except (TypeError, ValueError):
            return jsonify({
                "message": "Price must be a valid non-negative amount."
            }), 400

        # Validate optional image
        image = data.get('image')

        if image is not None and image != '':
            if not isinstance(image, str) or len(image) > 200:
                return jsonify({
                    "message": "Image URL or path must not exceed 200 characters."
                }), 400

            image = image.strip() or None
        else:
            image = None

        # Validate optional description
        description = data.get('description')

        if description is not None:
            if not isinstance(description, str):
                return jsonify({
                    "message": "Description must be text."
                }), 400

            description = description.strip() or None

        # Validate dates
        try:
            start_date = date.fromisoformat(data.get('start_date', ''))
            end_date = date.fromisoformat(data.get('end_date', ''))

        except (TypeError, ValueError):
            return jsonify({
                "message": "Enter valid start and end dates."
            }), 400

        if end_date < start_date:
            return jsonify({
                "message": "End date cannot be before the start date."
            }), 400

        try:
            trek.name = name
            trek.location = location
            trek.difficulty = difficulty
            trek.duration = (
                f"{duration_days} "
                f"{'day' if duration_days == 1 else 'days'}"
            )
            trek.total_slots = total_slots
            trek.available_slots = available_slots
            trek.price = price
            trek.image = image
            trek.description = description
            trek.start_date = start_date
            trek.end_date = end_date

            db.session.commit()

            return jsonify({
                "message": "Trek updated successfully.",
                "trek": {
                    "id": trek.id,
                    "name": trek.name,
                    "location": trek.location,
                    "difficulty": trek.difficulty,
                    "duration": trek.duration,
                    "available_slots": trek.available_slots,
                    "total_slots": trek.total_slots,
                    "price": trek.price,
                    "image": trek.image,
                    "description": trek.description,
                    "assigned_staff_id": trek.assigned_staff_id,
                    "status": trek.status,
                    "start_date": trek.start_date.isoformat(),
                    "end_date": trek.end_date.isoformat()
                }
            }), 200

        except Exception:
            db.session.rollback()
            app.logger.exception("Failed to update trek")

            return jsonify({
                "message": "Could not update the trek."
            }), 500
        
    @app.route('/admin/treks/<int:trek_id>',methods=['PUT'])
    @admin_required
    def edit_trek(trek_id):
        data=request.get_json()
        name=data.get('name')
        location=data.get('location')
        difficulty=data.get('difficulty')
        duration=data.get('duration')
        total_slots=data.get('total_slots')
        price=data.get('price')
        image = data.get("image")
        description=data.get('description')
        start_date=data.get('start_date')
        end_date=data.get('end_date')
        trek=Trek.query.filter_by(id=trek_id).first()
        if not trek:
            return jsonify({
                "message":"Trek not found"
            }),404
        if total_slots:
            if total_slots < booked:
                return jsonify({
                    "message":"Total slots cannot be less than booked seats."
                }),400
        
        if trek.start_date > trek.end_date:
            return jsonify({
                "message":"Start date cannot be greater than end date."
            }),400
        booked = trek.total_slots - trek.available_slots
        if name:
            trek.name=name
        if location:
            trek.location=location
        if difficulty:
            trek.difficulty=difficulty
        if duration:
            trek.duration=duration
        if total_slots:
            trek.total_slots=total_slots
            trek.available_slots=total_slots - booked
        if price:
            trek.price=price
        if image:
            trek.image=image
        if description:
            trek.description=description
        if start_date:
            trek.start_date=datetime.strptime(start_date, "%Y-%m-%d").date()
        if end_date:
            trek.end_date=datetime.strptime(end_date, "%Y-%m-%d").date()
        db.session.commit()
        redis_client.delete("open_treks")
        return jsonify({
            "message":"Trek updated successfully",
            "trek":{
                "id":trek.id,
                "name":trek.name,
                "location":trek.location,
                "difficulty":trek.difficulty,
                "duration":trek.duration,
                "total_slots":trek.total_slots,
                "available_slots":trek.available_slots,
                "price":trek.price,
                "image":trek.image,
                "description":trek.description,
                "start_date":trek.start_date,
                "end_date":trek.end_date
            }
        }),200
    
    @app.route('/admin/staff', methods =['GET'])
    @admin_required
    def get_staff():
        staff_members=User.query.filter_by(role='STAFF').all()
        staff_list=[]
        for staff in staff_members:
            staff_list.append({
                "id":staff.id,
                "username":staff.username,
                "email":staff.email,
                "phone":staff.phone,
                "is_active":staff.is_active,
                "created_at": staff.created_at.isoformat() if staff.created_at else None
            })
        return jsonify({
            "staff":staff_list
        }),200
    
    @app.route('/admin/staff', methods=['POST'])
    @admin_required
    def create_staff():
        data=request.get_json()
        username=data.get("username","").strip()
        email=data.get("email","").strip()
        password=data.get("password","").strip()
        phone=data.get("phone","").strip()
        if not username or not email or not password:
            return jsonify({
                "message": "Username, email and password are required"
            }), 400

        if len(password) < 8:
            return jsonify({
                "message": "Password must contain at least 8 characters"
            }), 400

        # Check duplicate username
        existing_username = User.query.filter_by(
            username=username
        ).first()

        if existing_username:
            return jsonify({
                "message": "Username already exists"
            }), 409

        # Check duplicate email
        existing_email = User.query.filter_by(
            email=email
        ).first()

        if existing_email:
            return jsonify({
                "message": "Email already exists"
            }), 409

        # Create staff account
        new_staff = User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            phone=phone if phone else None,
            role="STAFF",
            is_active=True
        )

        db.session.add(new_staff)
        db.session.commit()

        return jsonify({
            "message": "Staff created successfully",
            "staff": {
                "id": new_staff.id,
                "username": new_staff.username,
                "email": new_staff.email,
                "phone": new_staff.phone,
                "role": new_staff.role,
                "is_active": new_staff.is_active
            }
        }), 201

    
    @app.route('/admin/staff/<int:staff_id>', methods=['PUT'])
    @admin_required
    def update_staff(staff_id):

        staff = User.query.filter_by(
            id=staff_id,
            role="STAFF"
        ).first()

        if not staff:
            return jsonify({
                "message": "Staff member not found"
            }), 404

        data = request.get_json()

        username = data.get("username", staff.username).strip()
        email = data.get("email", staff.email).strip().lower()
        phone = data.get("phone", staff.phone)

        if not username or not email:
            return jsonify({
                "message": "Username and email are required"
            }), 400

        # Check username belongs to another user
        existing_username = User.query.filter(
            User.username == username,
            User.id != staff_id
        ).first()

        if existing_username:
            return jsonify({
                "message": "Username already exists"
            }), 409

        # Check email belongs to another user
        existing_email = User.query.filter(
            User.email == email,
            User.id != staff_id
        ).first()

        if existing_email:
            return jsonify({
                "message": "Email already exists"
            }), 409

        staff.username = username
        staff.email = email
        staff.phone = phone

        db.session.commit()

        return jsonify({
            "message": "Staff updated successfully"
        }), 200


    @app.route('/admin/staff/<int:staff_id>', methods=['DELETE'])
    @admin_required
    def deactivate_staff(staff_id):

        staff = User.query.filter_by(
            id=staff_id,
            role="STAFF"
        ).first()

        if not staff:
            return jsonify({
                "message": "Staff member not found"
            }), 404

        staff.is_active = False

        # Remove this staff member from future trek management
        treks = Trek.query.filter_by(
            assigned_staff_id=staff_id
        ).all()

        for trek in treks:
            trek.assigned_staff_id = None

        db.session.commit()

        return jsonify({
            "message": "Staff deactivated successfully"
        }), 200

    @app.route('/admin/treks/<int:trek_id>/staff-options', methods=['GET'])
    @admin_required
    def get_staff_options_for_trek(trek_id):
        """Return active staff profiles and their schedules for this trek period."""
        trek = Trek.query.get(trek_id)

        if trek is None:
            return jsonify({'message': 'Trek not found.'}), 404

        # Only active users whose role is STAFF can be assigned.
        staff_members = (
            User.query
            .filter(User.role == 'STAFF', User.is_active.is_(True))
            .order_by(User.username.asc())
            .all()
        )

        staff_ids = [staff.id for staff in staff_members]
        schedules_by_staff = {staff_id: [] for staff_id in staff_ids}

        if staff_ids:
            # Keep ongoing and future assignments. CLOSED treks are deliberately
            # included because closing bookings does not mean the trip is cancelled.
            # COMPLETED/CANCELLED treks no longer occupy a staff member's schedule.
            scheduled_treks = (
                Trek.query
                .filter(
                    Trek.assigned_staff_id.in_(staff_ids),
                    Trek.id != trek.id,
                    Trek.end_date >= date.today(),
                    db.func.upper(Trek.status).notin_(
                        ['COMPLETED', 'CANCELLED', 'CANCELED']
                    )
                )
                .order_by(Trek.start_date.asc())
                .all()
            )

            for scheduled_trek in scheduled_treks:
                # Date ranges are inclusive. A trek ending on the same date that
                # another trek starts is treated as a conflict.
                overlaps = (
                    scheduled_trek.start_date <= trek.end_date
                    and scheduled_trek.end_date >= trek.start_date
                )

                schedules_by_staff.setdefault(
                    scheduled_trek.assigned_staff_id, []
                ).append({
                    'id': scheduled_trek.id,
                    'name': scheduled_trek.name,
                    'location': scheduled_trek.location,
                    'start_date': scheduled_trek.start_date.isoformat(),
                    'end_date': scheduled_trek.end_date.isoformat(),
                    'status': scheduled_trek.status,
                    'is_conflict': overlaps
                })

        staff_payload = []

        for staff in staff_members:
            staff_schedule = schedules_by_staff.get(staff.id, [])
            has_conflict = any(item['is_conflict'] for item in staff_schedule)

            staff_payload.append({
                'id': staff.id,
                'username': staff.username,
                'email': staff.email,
                'phone': staff.phone,
                'is_active': bool(staff.is_active),
                'created_at': (
                    staff.created_at.isoformat()
                    if staff.created_at else None
                ),
                'is_available': not has_conflict,
                'scheduled_treks': staff_schedule
            })

        return jsonify({
            'trek': {
                'id': trek.id,
                'name': trek.name,
                'location': trek.location,
                'start_date': trek.start_date.isoformat(),
                'end_date': trek.end_date.isoformat()
            },
            'staff': staff_payload
        }), 200

    @app.route('/admin/treks/<int:trek_id>/assign-staff', methods=['PUT'])
    @admin_required
    def assign_staff_to_trek(trek_id):
        """Assign/unassign staff while rejecting overlapping trek schedules."""
        trek = Trek.query.get(trek_id)

        if trek is None:
            return jsonify({'message': 'Trek not found.'}), 404

        data = request.get_json(silent=True)

        if not isinstance(data, dict) or 'staff_id' not in data:
            return jsonify({
                'message': "Request body must contain 'staff_id'. Use null to unassign."
            }), 400

        raw_staff_id = data.get('staff_id')

        # Explicit unassignment.
        if raw_staff_id is None:
            try:
                trek.assigned_staff_id = None
                db.session.commit()
                return jsonify({
                    'message': 'Staff member removed from this trek.',
                    'trek_id': trek.id,
                    'assigned_staff_id': None
                }), 200
            except Exception:
                db.session.rollback()
                current_app.logger.exception('Could not remove trek staff assignment')
                return jsonify({'message': 'Could not remove the staff assignment.'}), 500

        # bool is a subclass of int in Python, so reject it explicitly.
        if isinstance(raw_staff_id, bool):
            return jsonify({'message': 'staff_id must be a valid staff ID or null.'}), 400

        try:
            staff_id = int(raw_staff_id)
        except (TypeError, ValueError):
            return jsonify({'message': 'staff_id must be a valid staff ID or null.'}), 400

        staff = User.query.filter(
            User.id == staff_id,
            User.role == 'STAFF',
            User.is_active.is_(True)
        ).first()

        if staff is None:
            return jsonify({
                'message': 'Staff member not found, inactive, or not a STAFF account.'
            }), 404

        trek_status = (trek.status or '').upper()
        if trek_status in ('COMPLETED', 'CANCELLED', 'CANCELED'):
            return jsonify({
                'message': 'Staff cannot be assigned to a completed or cancelled trek.'
            }), 400

        # Conflict rule: [existing.start_date, existing.end_date] intersects
        # [trek.start_date, trek.end_date]. Exclude this trek so the currently
        # assigned staff member can remain assigned or be selected again.
        conflicting_treks = (
            Trek.query
            .filter(
                Trek.assigned_staff_id == staff.id,
                Trek.id != trek.id,
                Trek.start_date <= trek.end_date,
                Trek.end_date >= trek.start_date,
                db.func.upper(Trek.status).notin_(
                    ['COMPLETED', 'CANCELLED', 'CANCELED']
                )
            )
            .order_by(Trek.start_date.asc())
            .all()
        )

        if conflicting_treks:
            conflict_details = [{
                'id': item.id,
                'name': item.name,
                'location': item.location,
                'start_date': item.start_date.isoformat(),
                'end_date': item.end_date.isoformat(),
                'status': item.status
            } for item in conflicting_treks]

            return jsonify({
                'message': (
                    f'{staff.username} is already assigned to another trek '
                    'during these dates. Choose an available staff member.'
                ),
                'conflicts': conflict_details
            }), 409

        try:
            trek.assigned_staff_id = staff.id
            db.session.commit()

            return jsonify({
                'message': f'{staff.username} assigned to {trek.name} successfully.',
                'trek_id': trek.id,
                'assigned_staff_id': staff.id,
                'assigned_staff': {
                    'id': staff.id,
                    'username': staff.username,
                    'email': staff.email,
                    'phone': staff.phone
                }
            }), 200

        except Exception:
            db.session.rollback()
            current_app.logger.exception('Could not assign staff to trek')
            return jsonify({'message': 'Could not save the staff assignment.'}), 500

    @app.route('/admin/bookings', methods=['GET'])
    @admin_required
    def get_admin_bookings():
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)

        page = max(page or 1, 1)
        per_page = min(max(per_page or 10, 1), 50)

        # Get search and filter parameters
        search = request.args.get('search', '').strip()
        status = request.args.get('status', '').strip().upper()

        booking_query = (
            Booking.query
            .outerjoin(User, Booking.user_id == User.id)
            .outerjoin(Trek, Booking.trek_id == Trek.id)
        )

        # Search by booking, user or trek details
        if search:
            search_pattern = f"%{search[:100]}%"

            booking_query = booking_query.filter(
                or_(
                    cast(Booking.id, String).ilike(search_pattern),
                    cast(Booking.user_id, String).ilike(search_pattern),
                    User.username.ilike(search_pattern),
                    User.email.ilike(search_pattern),
                    Trek.name.ilike(search_pattern),
                    Trek.location.ilike(search_pattern)
                )
            )

        # Filter by booking status
        if status:
            booking_query = booking_query.filter(
                func.upper(
                    func.coalesce(Booking.status, '')
                ) == status
            )

        # Sort latest bookings first
        booking_query = booking_query.order_by(
            Booking.booking_date.desc(),
            Booking.id.desc()
        )

        # Apply pagination
        paginated_bookings = booking_query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )

        # ---------------------------------------------------
        # BOOKING STATISTICS
        # ---------------------------------------------------

        total_bookings = Booking.query.count()

        booked_count = (
            Booking.query
            .filter(func.upper(Booking.status) == 'BOOKED')
            .count()
        )

        cancelled_count = (
            Booking.query
            .filter(func.upper(Booking.status) == 'CANCELLED')
            .count()
        )

        completed_count = (
            Booking.query
            .filter(func.upper(Booking.status) == 'COMPLETED')
            .count()
        )

        total_participants = (
            db.session.query(
                func.coalesce(func.sum(Booking.participants), 0)
            )
            .filter(
                func.upper(
                    func.coalesce(Booking.status, '')
                ) != 'CANCELLED'
            )
            .scalar()
        )

        # ---------------------------------------------------
        # CONVERT BOOKINGS INTO JSON
        # ---------------------------------------------------

        booking_list = []

        for booking in paginated_bookings.items:

            user = booking.user
            trek = booking.trek

            # User details
            user_data = None

            if user:
                user_data = {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'phone': user.phone
                }

            # Assigned staff details
            assigned_staff_name = None

            if trek and trek.staff:
                assigned_staff_name = trek.staff.username

            # Trek details
            trek_data = None

            if trek:
                trek_data = {
                    'id': trek.id,
                    'name': trek.name,
                    'location': trek.location,
                    'difficulty': trek.difficulty,
                    'duration': trek.duration,
                    'start_date': (
                        trek.start_date.isoformat()
                        if trek.start_date else None
                    ),
                    'end_date': (
                        trek.end_date.isoformat()
                        if trek.end_date else None
                    ),
                    'status': trek.status,
                    'assigned_staff': assigned_staff_name
                }

            booking_data = {
                'id': booking.id,
                'booking_date': (
                    booking.booking_date.isoformat()
                    if booking.booking_date else None
                ),
                'participants': int(booking.participants or 1),
                'total_amount': (
                    float(booking.total_amount)
                    if booking.total_amount is not None else 0
                ),
                'status': booking.status,
                'payment_status': booking.payment_status,
                'user': user_data,
                'trek': trek_data
            }

            booking_list.append(booking_data)

        # ---------------------------------------------------
        # FINAL RESPONSE
        # ---------------------------------------------------

        return jsonify({
            'message': 'Bookings fetched successfully.',

            'bookings': booking_list,

            'summary': {
                'total_bookings': total_bookings,
                'booked': booked_count,
                'cancelled': cancelled_count,
                'completed': completed_count,
                'total_participants': int(total_participants or 0)
            },

            'pagination': {
                'page': paginated_bookings.page,
                'per_page': paginated_bookings.per_page,
                'total': paginated_bookings.total,
                'pages': max(paginated_bookings.pages, 1)
            }

        }), 200

    @app.route('/admin/users', methods=['GET'])
    @admin_required
    def get_admin_users():

        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)

        page = max(page or 1, 1)
        per_page = min(max(per_page or 10, 1), 50)

        search = request.args.get('search', '').strip()
        status = request.args.get('status', '').strip().upper()
        booking_stats = (
            db.session.query(
                Booking.user_id.label('user_id'),

                func.count(
                    Booking.id
                ).label('booking_count'),

                func.coalesce(
                    func.sum(
                        func.coalesce(Booking.participants, 1)
                    ),
                    0
                ).label('participant_count'),

                func.max(
                    Booking.booking_date
                ).label('last_booking_date')

            )
            .group_by(Booking.user_id)
            .subquery()
        )

        user_query = (
            db.session.query(
                User,

                func.coalesce(
                    booking_stats.c.booking_count, 0
                ).label('booking_count'),

                func.coalesce(
                    booking_stats.c.participant_count, 0
                ).label('participant_count'),

                booking_stats.c.last_booking_date

            )
            .outerjoin(
                booking_stats,
                User.id == booking_stats.c.user_id
            )
            .filter(User.role == 'USER')
        )
        if search:
            search_pattern = f"%{search[:100]}%"

            user_query = user_query.filter(
                or_(
                    cast(User.id, String).ilike(search_pattern),
                    User.username.ilike(search_pattern),
                    User.email.ilike(search_pattern),
                    User.phone.ilike(search_pattern)
                )
            )

        if status == 'ACTIVE':

            user_query = user_query.filter(
                User.is_active.is_(True)
            )

        elif status == 'INACTIVE':

            user_query = user_query.filter(
                or_(
                    User.is_active.is_(False),
                    User.is_active.is_(None)
                )
            )

        elif status:
            return jsonify({
                'message': 'Invalid user status filter.'
            }), 400

        user_query = user_query.order_by(
            User.created_at.desc(),
            User.id.desc()
        )

        paginated_users = user_query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )

        total_users = (
            User.query
            .filter(User.role == 'USER')
            .count()
        )

        active_users = (
            User.query
            .filter(
                User.role == 'USER',
                User.is_active.is_(True)
            )
            .count()
        )

        inactive_users = total_users - active_users

        total_bookings = (
            db.session.query(
                func.count(Booking.id)
            )
            .join(
                User,
                Booking.user_id == User.id
            )
            .filter(User.role == 'USER')
            .scalar()
        ) or 0

        user_list = []

        for row in paginated_users.items:

            user = row[0]
            booking_count = row[1]
            participant_count = row[2]
            last_booking_date = row[3]

            user_data = {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'phone': user.phone,
                'role': user.role,
                'is_active': bool(user.is_active),

                'created_at': (
                    user.created_at.isoformat()
                    if user.created_at else None
                ),

                'booking_count': int(booking_count or 0),

                'participant_count': int(
                    participant_count or 0
                ),

                'last_booking_date': (
                    last_booking_date.isoformat()
                    if last_booking_date else None
                )
            }

            user_list.append(user_data)

        return jsonify({

            'message': 'Users fetched successfully.',

            'users': user_list,

            'summary': {
                'total_users': total_users,
                'active_users': active_users,
                'inactive_users': inactive_users,
                'total_bookings': int(total_bookings)
            },

            'pagination': {
                'page': paginated_users.page,
                'per_page': paginated_users.per_page,
                'total': paginated_users.total,
                'pages': max(paginated_users.pages, 1)
            }

        }), 200


    @app.route('/admin/reports', methods=['GET'])
    @admin_required
    def get_admin_reports():
        current_year = date.today().year

        year = request.args.get(
            'year',
            default=current_year,
            type=int
        )

        if year < 2000 or year > current_year:
            return jsonify({
                'message': 'Please select a valid reporting year.'
            }), 400

        year_start_date = date(year, 1, 1)
        next_year_start_date = date(year + 1, 1, 1)

        year_start_datetime = datetime(year, 1, 1)
        next_year_start_datetime = datetime(year + 1, 1, 1)

        completed_trek_condition = (
            func.upper(
                func.coalesce(Trek.status, '')
            ) == 'COMPLETED'
        )

        not_cancelled_booking_condition = (
            func.upper(
                func.coalesce(Booking.status, '')
            ) != 'CANCELLED'
        )

        # We use Trek.end_date for activity reports because
        # the graph should show when a trek was conducted,
        # not when the user originally booked it.

        completed_trek_year_conditions = [
            completed_trek_condition,
            Trek.end_date >= year_start_date,
            Trek.end_date < next_year_start_date
        ]

        booking_year_conditions = [
            Booking.booking_date >= year_start_datetime,
            Booking.booking_date < next_year_start_datetime
        ]

        completed_treks = (
            Trek.query
            .filter(*completed_trek_year_conditions)
            .count()
        )

        month_names = [
            'Jan', 'Feb', 'Mar', 'Apr',
            'May', 'Jun', 'Jul', 'Aug',
            'Sep', 'Oct', 'Nov', 'Dec'
        ]

        # SQLite strftime extracts the month from Trek.end_date.
        monthly_trek_expression = func.strftime(
            '%m',
            Trek.end_date
        )

        monthly_trek_rows = (
            db.session.query(
                monthly_trek_expression,
                func.count(Trek.id)
            )
            .filter(
                *completed_trek_year_conditions
            )
            .group_by(
                monthly_trek_expression
            )
            .all()
        )

        monthly_trek_counts = {
            int(month): int(count)
            for month, count in monthly_trek_rows
            if month is not None
        }

        monthly_participant_expression = func.strftime(
            '%m',
            Trek.end_date
        )

        participant_sum_expression = func.sum(
            func.coalesce(Booking.participants, 1)
        )

        monthly_participant_rows = (
            db.session.query(
                monthly_participant_expression,
                participant_sum_expression
            )
            .join(
                Trek,
                Booking.trek_id == Trek.id
            )
            .filter(
                *completed_trek_year_conditions,
                not_cancelled_booking_condition
            )
            .group_by(
                monthly_participant_expression
            )
            .all()
        )

        monthly_participant_counts = {
            int(month): int(count or 0)
            for month, count in monthly_participant_rows
            if month is not None
        }


        monthly_activity = []

        for month_number in range(1, 13):

            monthly_activity.append({
                'month': month_names[month_number - 1],

                'treks_conducted': monthly_trek_counts.get(
                    month_number, 0
                ),

                'participants': monthly_participant_counts.get(
                    month_number, 0
                )
            })

        total_participants = (
            db.session.query(
                func.coalesce(
                    func.sum(
                        func.coalesce(Booking.participants, 1)
                    ),
                    0
                )
            )
            .join(
                Trek,
                Booking.trek_id == Trek.id
            )
            .filter(
                *completed_trek_year_conditions,
                not_cancelled_booking_condition
            )
            .scalar()
        ) or 0

        unique_users_participated = (
            db.session.query(
                func.count(
                    func.distinct(Booking.user_id)
                )
            )
            .join(
                Trek,
                Booking.trek_id == Trek.id
            )
            .filter(
                *completed_trek_year_conditions,
                not_cancelled_booking_condition
            )
            .scalar()
        ) or 0



        total_bookings = (
            Booking.query
            .filter(*booking_year_conditions)
            .count()
        )

        booking_status_expression = func.upper(
            func.coalesce(Booking.status, 'UNKNOWN')
        )

        booking_status_rows = (
            db.session.query(
                booking_status_expression,
                func.count(Booking.id)
            )
            .filter(
                *booking_year_conditions
            )
            .group_by(
                booking_status_expression
            )
            .order_by(
                booking_status_expression.asc()
            )
            .all()
        )

        booking_status = [
            {
                'status': status,
                'count': int(count)
            }
            for status, count in booking_status_rows
        ]

        popular_participant_sum = func.sum(
            func.coalesce(Booking.participants, 1)
        )

        popular_trek_rows = (
            db.session.query(
                Trek.id,
                Trek.name,
                Trek.location,
                func.count(Booking.id),
                popular_participant_sum
            )
            .join(
                Booking,
                Booking.trek_id == Trek.id
            )
            .filter(
                *completed_trek_year_conditions,
                not_cancelled_booking_condition
            )
            .group_by(
                Trek.id,
                Trek.name,
                Trek.location
            )
            .order_by(
                popular_participant_sum.desc(),
                func.count(Booking.id).desc(),
                Trek.id.asc()
            )
            .limit(5)
            .all()
        )

        popular_treks = []

        for row in popular_trek_rows:

            popular_treks.append({
                'id': row[0],
                'name': row[1],
                'location': row[2],
                'bookings': int(row[3] or 0),
                'participants': int(row[4] or 0)
            })

        trek_status_expression = func.upper(
            func.coalesce(Trek.status, 'UNKNOWN')
        )

        trek_status_rows = (
            db.session.query(
                trek_status_expression,
                func.count(Trek.id)
            )
            .group_by(
                trek_status_expression
            )
            .order_by(
                trek_status_expression.asc()
            )
            .all()
        )

        trek_status = [
            {
                'status': status,
                'count': int(count)
            }
            for status, count in trek_status_rows
        ]

        return jsonify({

            'message': 'Reports generated successfully.',

            'year': year,

            'summary': {
                'completed_treks': int(completed_treks),

                'total_participants': int(total_participants),

                'unique_users_participated': int(
                    unique_users_participated
                ),

                'total_bookings': int(total_bookings)
            },

            'monthly_activity': monthly_activity,

            'booking_status': booking_status,

            'popular_treks': popular_treks,

            'trek_status': trek_status

        }), 200

    @app.route('/user/dashboard', methods=['GET'])
    @user_required
    def user_dashboard():

        user_id = int(get_jwt_identity())

        # All bookings of the user
        bookings = Booking.query.filter_by(
            user_id=user_id
        ).all()

        # Active bookings
        active_bookings = [
            booking for booking in bookings
            if booking.status == "BOOKED"
        ]

        # Completed bookings
        completed_bookings = [
            booking for booking in bookings
            if booking.status == "COMPLETED"
        ]

        # Upcoming bookings
        upcoming_bookings = [
            booking for booking in active_bookings
            if booking.trek.start_date >= datetime.now().date()
        ]

        # Favourite difficulty
        difficulty_count = {}

        for booking in active_bookings:

            difficulty = booking.trek.difficulty

            difficulty_count[difficulty] = (
                difficulty_count.get(difficulty, 0) + 1
            )

        if difficulty_count:
            favourite_difficulty = max(
                difficulty_count,
                key=difficulty_count.get
            )
        else:
            favourite_difficulty = "None"

        # Upcoming trek data
        upcoming_list = []

        for booking in upcoming_bookings:

            upcoming_list.append({
                "booking_id": booking.id,
                "trek_id": booking.trek_id,
                "name": booking.trek.name,
                "location": booking.trek.location,
                "difficulty": booking.trek.difficulty,
                "duration": booking.trek.duration,
                "image": booking.trek.image,
                "price": booking.trek.price,
                "participants": booking.participants,
                "start_date": booking.trek.start_date.strftime("%Y-%m-%d"),
                "end_date": booking.trek.end_date.strftime("%Y-%m-%d")
            })

        # Recent bookings
        recent_bookings = sorted(
            bookings,
            key=lambda booking: booking.booking_date,
            reverse=True
        )[:5]

        recent_list = []

        for booking in recent_bookings:

            recent_list.append({
                "id": booking.id,
                "trek_name": booking.trek.name,
                "location": booking.trek.location,
                "status": booking.status,
                "date": booking.booking_date.strftime("%Y-%m-%d")
            })

        return jsonify({

            "total_bookings": len(bookings),

            "completed": len(completed_bookings),

            "upcoming_treks": len(upcoming_bookings),

            "favourite_difficulty": favourite_difficulty,

            "upcoming": upcoming_list,

            "recent_bookings": recent_list

        }), 200

    @app.route('/user/treks', methods=['GET'])
    @user_required
    def get_open_treks():

        cache_key = "open_treks"

        # Check Redis
        cached_treks = redis_client.get(cache_key)

        if cached_treks:
            print("CACHE HIT")
            return jsonify(json.loads(cached_treks)), 200

        print("CACHE MISS")

        # Get data from database
        treks = Trek.query.filter_by(status='OPEN').all()

        trek_list = []

        for trek in treks:
            trek_list.append({
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "total_slots": trek.total_slots,
                "available_slots": trek.available_slots,
                "price": trek.price,
                "image": trek.image,
                "description": trek.description,
                "start_date": trek.start_date.strftime("%Y-%m-%d"),
                "end_date": trek.end_date.strftime("%Y-%m-%d"),
                "status": trek.status
            })

        # Store in Redis for 5 minutes
        redis_client.setex(
            cache_key,
            300,
            json.dumps(trek_list)
        )

        return jsonify(trek_list), 200
    
    @app.route('/user/treks/search', methods=['GET'])
    @user_required
    def search_open_treks():
        query = request.args.get('query')
        difficulty = request.args.get('difficulty')
        location = request.args.get('location')
        duration = request.args.get('duration')

        filters = [
            Trek.status == 'OPEN'
        ]
        if query:
            filters.append(
                or_(
                    Trek.name.ilike(f"%{query}%"),
                    Trek.location.ilike(f"%{query}%"),
                    Trek.difficulty.ilike(f"%{query}%")
                )
            )

        if difficulty:
            filters.append(Trek.difficulty == difficulty)
        if location:
            filters.append(Trek.location.ilike(f"%{location}%"))
        if duration == "1-3":
            filters.append(Trek.duration.between(1, 3))

        elif duration == "4-6":
            filters.append(Trek.duration.between(4, 6))

        elif duration == "7+":
            filters.append(Trek.duration >= 7)

        treks = Trek.query.filter(*filters).all()

        trek_list = []

        for trek in treks:

            trek_list.append({
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "total_slots": trek.total_slots,
                "available_slots": trek.available_slots,
                "price": trek.price,
                "image": trek.image,
                "description": trek.description,
                "start_date": trek.start_date.strftime("%Y-%m-%d"),
                "end_date": trek.end_date.strftime("%Y-%m-%d"),
                "status": trek.status
            })

        return jsonify(trek_list), 200
    
    @app.route('/user/treks/<int:trek_id>', methods=['GET'])
    @user_required
    def get_trek_details(trek_id):

        trek = Trek.query.filter_by(
            id=trek_id,
            status='OPEN'
        ).first()

        if not trek:
            return jsonify({
                "message": "Trek not found"
            }), 404

        return jsonify({
            "id": trek.id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty,
            "duration": trek.duration,
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots,
            "price": trek.price,
            "image": trek.image,
            "description": trek.description,
            "start_date": trek.start_date.strftime("%Y-%m-%d"),
            "end_date": trek.end_date.strftime("%Y-%m-%d"),
            "status": trek.status
        }), 200

    @app.route('/user/bookings',methods=['POST'])
    @user_required
    def create_booking():
        data=request.get_json()
        trek_id=data.get('trek_id')
        participants=data.get('participants',1)
        user_id=int(get_jwt_identity())
        if not trek_id:
            return jsonify({
                "message":"Trek ID is required"
            }),400
        if participants < 1:
            return jsonify({
                "message": "Participants must be at least 1"
            }), 400
        trek=Trek.query.filter_by(id=trek_id).first()
        if not trek:
            return jsonify({
                "message":"Trek not found"
            }),404
        if trek.status != "OPEN":
            return jsonify({
                "message":"Trek is not open for booking"
            }),400
        if participants > trek.available_slots:
            return jsonify({
                "message":"Not enough available slots"
            }),400
        existing_booking = Booking.query.filter_by(
            user_id=user_id,
            trek_id=trek_id,
            status="BOOKED"
        ).first()

        if existing_booking and existing_booking.status == "BOOKED":
            return jsonify({
                "message": "You have already booked this trek"
            }), 409

        total_amount = participants * trek.price

        if existing_booking:
            # Reuse cancelled booking
            booking = existing_booking
            booking.participants = participants
            booking.total_amount = total_amount
            booking.status = "BOOKED"
            booking.payment_status = "PENDING"

        else:
            # First booking
            booking = Booking(
                user_id=user_id,
                trek_id=trek_id,
                participants=participants,
                total_amount=total_amount,
                status="BOOKED",
                payment_status="PENDING"
            )

            db.session.add(booking)

        trek.available_slots -= participants

        db.session.commit()

        return jsonify({
            "message": "Trek booked successfully",
            "booking": {
                "id": booking.id,
                "trek_id": booking.trek_id,
                "participants": booking.participants,
                "total_amount": booking.total_amount,
                "status": booking.status,
                "payment_status": booking.payment_status
            }
        }), 201
        
    @app.route('/user/bookings',methods=['GET'])
    @user_required
    def get_user_bookings():
        user_id=int(get_jwt_identity())
        bookings=Booking.query.filter_by(user_id=user_id).all()
        booking_list=[]
        for booking in bookings:
            booking_list.append({
                "id": booking.id,
                "trek_id": booking.trek_id,
                "trek_name": booking.trek.name,
                "location": booking.trek.location,
                "difficulty": booking.trek.difficulty,
                "duration": booking.trek.duration,
                "image": booking.trek.image,
                "start_date": booking.trek.start_date.strftime("%Y-%m-%d"),
                "end_date": booking.trek.end_date.strftime("%Y-%m-%d"),
                "participants": booking.participants,
                "total_amount": booking.total_amount,
                "status": booking.status,
                "payment_status": booking.payment_status,
                "booking_date": booking.booking_date.strftime("%Y-%m-%d %H:%M:%S")
            })
        return jsonify(booking_list),200
    
    @app.route('/user/profile',methods=['GET','PUT'])
    @user_required
    def user_profile():
        user_id=int(get_jwt_identity())
        this_user=User.query.filter_by(id=user_id).first()
        if not this_user:
            return jsonify({
                "message":"User not found"
            }),404
        if request.method == 'GET':
            return jsonify({
                "user": {
                    'username':this_user.username,
                    'email':this_user.email,
                    'phone':this_user.phone,
                    'role':this_user.role
                }
            }),200
    
        if request.method == "PUT":
            data = request.get_json(silent=True)
            if not isinstance(data, dict):
                return jsonify({
                    "message": "Invalid JSON data"
                }), 400
            username=data.get('username')
            email=data.get('email')
            phone=data.get('phone')
            if username:
                this_user.username=username
            if email:
                this_user.email=email
            if phone:
                this_user.phone=phone
            duplicate_conditions=[]
            if username:
                duplicate_conditions.append(User.username==username)
            if email:
                duplicate_conditions.append(User.email==email)
            if duplicate_conditions:
                existing_user = User.query.filter(
                    User.id != user_id,
                    or_(*duplicate_conditions)
                ).first()

                if existing_user:
                    return jsonify({
                        "message": "Username or email belongs to another user"
                    }), 409
            if username:
                this_user.username=username
            if email:
                this_user.email=email
            if phone:
                this_user.phone=phone or None
            db.session.commit()
            return jsonify({
                "message":"Profile updated successfully",
                "user":{
                    'username':this_user.username,
                    'email':this_user.email,
                    'phone':this_user.phone,
                    'role':this_user.role
                }
            }),200 
        

    @app.route('/user/change-password', methods=['PUT'])
    @user_required
    def change_user_password():
        user_id = int(get_jwt_identity())
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "message": "Invalid request data"
            }), 400

        current_password = data.get('current_password')
        new_password = data.get('new_password')

        if not isinstance(current_password, str) or not isinstance(new_password, str):
            return jsonify({
                "message": "Current password and new password are required"
            }), 400

        if not current_password or not new_password:
            return jsonify({
                "message": "Current password and new password are required"
            }), 400

        if len(new_password) < 8:
            return jsonify({
                "message": "New password must contain at least 8 characters"
            }), 400

        this_user = User.query.filter_by(id=user_id).first()

        if not this_user:
            return jsonify({
                "message": "User not found"
            }), 404

        if not check_password_hash(this_user.password, current_password):
            return jsonify({
                "message": "Current password is incorrect"
            }), 400

        if check_password_hash(this_user.password, new_password):
            return jsonify({
                "message": "New password must differ from your current password"
            }), 400

        this_user.password = generate_password_hash(new_password)
        db.session.commit()

        return jsonify({
            "message": "Password changed successfully"
        }), 200
    
    @app.route('/user/bookings/<int:booking_id>/cancel',methods=['PATCH'])
    @user_required
    def cancel_booking(booking_id):
        user_id=int(get_jwt_identity())
        booking=Booking.query.filter_by(id=booking_id,user_id=user_id).first()
        if not booking:
            return jsonify({
                "message":"Booking not found"
            }),404
        if booking.status != "BOOKED":
            return jsonify({
                "message":"Booking cannot be cancelled"
            }),400
        if booking.trek.status in ["STARTED", "COMPLETED"]:
            return jsonify({
                "message": "Cannot cancel booking after trek has started"
            }), 400
        booking.status="CANCELLED"
        booking.trek.available_slots += booking.participants
        db.session.commit()
        redis_client.delete("open_treks")
        return jsonify({
            "message":"Booking cancelled successfully",
            "booking":{
                "id":booking.id,
                "trek_name":booking.trek.name,
                "participants":booking.participants,
                "total_amount":booking.total_amount,
                "status":booking.status,
                "payment_status":booking.payment_status,
                "booking_date":booking.booking_date.strftime("%Y-%m-%d %H:%M:%S")
            }
        }),200
    
    @app.route('/user/history',methods=['GET'])
    @user_required
    def get_trek_history():
        user_id=int(get_jwt_identity())
        bookings=(
            Booking.query.filter_by(user_id=user_id).order_by(Booking.booking_date.desc()).all()
        )
        history=[]
        for booking in bookings:
            trek=booking.trek
            if trek is None:
                continue
            if booking.status == "CANCELLED":
                history_status = "CANCELLED"
            elif trek.status == "COMPLETED":
                history_status = "COMPLETED"
            elif trek.status == "STARTED":
                history_status = "ONGOING"
            elif trek.status == "BOOKED":
                history_status = "UPCOMING"
            else:
                history_status = "OTHER"
            history.append({
                "booking_id": booking.id,
                "trek_id": trek.id,
                "trek_name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "image": trek.image,
                "start_date": trek.start_date.strftime("%Y-%m-%d"),
                "end_date": trek.end_date.strftime("%Y-%m-%d"),
                "participants": booking.participants,
                "total_amount": booking.total_amount,
                "status": booking.status,
                "payment_status": booking.payment_status,
                "booking_date": booking.booking_date.strftime("%Y-%m-%d") if booking.booking_date else None,
                "history_status": history_status
            })
        summary = {
            "completed" : sum (
                1 for item in history if item["history_status"] == "COMPLETED"
            ),
            "ongoing" : sum (
                1 for item in history if item["history_status"] == "ONGOING"
            ),
            "upcoming" : sum (
                1 for item in history if item["history_status"] == "UPCOMING"
            ),
            "cancelled" : sum (
                1 for item in history if item["history_status"] == "CANCELLED"
            )
        }
        return jsonify({
            "treks": history,
            "summary": summary
        }), 200


    @app.route('/staff/dashboard', methods=['GET'])
    @jwt_required()
    def staff_dashboard():

        identity = get_jwt_identity()

        try:
            staff_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({
                'message': 'Invalid staff authentication.'
            }), 401

        staff = db.session.get(User, staff_id)

        if (
            staff is None
            or str(staff.role).upper() != 'STAFF'
            or not bool(staff.is_active)
        ):
            return jsonify({
                'message': 'Active staff access is required.'
            }), 403

        today = date.today()

        assigned_treks = (
            Trek.query
            .filter(
                Trek.assigned_staff_id == staff.id
            )
            .order_by(
                Trek.start_date.asc(),
                Trek.id.asc()
            )
            .all()
        )

        trek_ids = [trek.id for trek in assigned_treks]

        booking_counts = {}

        unique_registered_users = 0

        if trek_ids:

            booking_status_condition = func.upper(
                func.coalesce(Booking.status, '')
            ).in_(STAFF_DASHBOARD_BOOKING_STATUSES)

            booking_rows = (
                db.session.query(
                    Booking.trek_id,

                    func.count(
                        func.distinct(Booking.user_id)
                    ).label('registered_users'),

                    func.coalesce(
                        func.sum(
                            func.coalesce(Booking.participants, 1)
                        ),
                        0
                    ).label('total_participants')

                )
                .filter(
                    Booking.trek_id.in_(trek_ids),
                    booking_status_condition
                )
                .group_by(
                    Booking.trek_id
                )
                .all()
            )

            for row in booking_rows:

                booking_counts[row.trek_id] = {
                    'registered_users': int(row.registered_users or 0),
                    'total_participants': int(row.total_participants or 0)
                }

            unique_registered_users = (
                db.session.query(
                    func.count(
                        func.distinct(Booking.user_id)
                    )
                )
                .filter(
                    Booking.trek_id.in_(trek_ids),
                    booking_status_condition
                )
                .scalar()
            ) or 0

        trek_list = []

        for trek in assigned_treks:

            counts = booking_counts.get(
                trek.id,
                {
                    'registered_users': 0,
                    'total_participants': 0
                }
            )

            trek_status = str(
                trek.status or 'UNKNOWN'
            ).upper()

            trek_data = {

                'id': trek.id,

                'name': trek.name,

                'location': trek.location,

                'difficulty': trek.difficulty,

                'duration': trek.duration,

                'start_date': (
                    trek.start_date.isoformat()
                    if trek.start_date else None
                ),

                'end_date': (
                    trek.end_date.isoformat()
                    if trek.end_date else None
                ),

                'available_slots': int(
                    trek.available_slots or 0
                ),

                'total_slots': int(
                    trek.total_slots or 0
                ),

                'status': trek_status,

                'registered_users': counts['registered_users'],

                'total_participants': counts['total_participants']

            }

            trek_list.append(trek_data)

        today_treks = []

        for trek in trek_list:

            start_date = (
                date.fromisoformat(trek['start_date'])
                if trek['start_date'] else None
            )

            end_date = (
                date.fromisoformat(trek['end_date'])
                if trek['end_date'] else None
            )

            is_scheduled_today = (
                start_date is not None
                and end_date is not None
                and start_date <= today <= end_date
            )

            is_active_status = trek['status'] not in (
                'COMPLETED',
                'CANCELLED',
                'CANCELED'
            )

            if is_scheduled_today and is_active_status:
                today_treks.append(trek)

        upcoming_treks = []

        for trek in trek_list:

            start_date = (
                date.fromisoformat(trek['start_date'])
                if trek['start_date'] else None
            )

            is_future_trek = (
                start_date is not None
                and start_date > today
            )

            is_active_status = trek['status'] not in (
                'COMPLETED',
                'CANCELLED',
                'CANCELED'
            )

            if is_future_trek and is_active_status:
                upcoming_treks.append(trek)

        # Return only the next five upcoming treks.
        upcoming_treks = upcoming_treks[:5]


        total_treks = len(assigned_treks)

        total_participants = sum(
            item['total_participants']
            for item in trek_list
        )

        open_treks = sum(
            1
            for trek in assigned_treks
            if str(trek.status or '').upper() == 'OPEN'
        )

        summary = {

            'total_treks': total_treks,

            'registered_users': int(
                unique_registered_users
            ),

            'total_participants': int(
                total_participants
            ),

            'open_treks': int(
                open_treks
            ),

            'today_treks': len(today_treks),

            'upcoming_treks': len(upcoming_treks)

        }

        return jsonify({

            'message': 'Staff dashboard loaded successfully.',

            'staff': {
                'id': staff.id,
                'username': staff.username,
                'email': staff.email,
                'phone': staff.phone
            },

            'server_date': today.isoformat(),

            'summary': summary,

            'treks': trek_list,

            'today_treks': today_treks,

            'upcoming_treks': upcoming_treks

        }), 200


    @app.route('/staff/treks/<int:trek_id>/manage', methods=['PUT'])
    @jwt_required()
    def staff_manage_assigned_trek(trek_id):

        identity = get_jwt_identity()

        try:
            staff_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({
                'message': 'Invalid staff authentication.'
            }), 401

        staff = User.query.filter(
            User.id == staff_id,
            User.role == 'STAFF',
            User.is_active.is_(True)
        ).first()

        if staff is None:
            return jsonify({
                'message': 'Active staff access is required.'
            }), 403

        trek = Trek.query.filter_by(
            id=trek_id,
            assigned_staff_id=staff.id
        ).first()

        if trek is None:
            return jsonify({
                'message': 'Trek not found or not assigned to you.'
            }), 404


        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not data:
            return jsonify({
                'message': 'Provide available_slots and/or status.'
            }), 400

        allowed_fields = {
            'available_slots',
            'status'
        }

        unexpected_fields = set(data.keys()) - allowed_fields

        if unexpected_fields:
            return jsonify({
                'message': (
                    'Only available_slots and status '
                    'can be updated by Staff.'
                )
            }), 400

        current_status = str(
            trek.status or ''
        ).strip().upper()

        requested_status = current_status

        if 'status' in data:

            if not isinstance(data['status'], str):
                return jsonify({
                    'message': 'Status must be a valid string.'
                }), 400

            requested_status = data['status'].strip().upper()

            allowed_statuses = {
                'OPEN',
                'CLOSED',
                'STARTED',
                'COMPLETED'
            }

            if requested_status not in allowed_statuses:
                return jsonify({
                    'message': (
                        'Status must be OPEN, CLOSED, '
                        'STARTED or COMPLETED.'
                    )
                }), 400

            if current_status in {'OPEN', 'CLOSED'}:

                allowed_transitions = {
                    'OPEN',
                    'CLOSED',
                    'STARTED'
                }

            elif current_status == 'STARTED':

                allowed_transitions = {
                    'STARTED',
                    'COMPLETED'
                }

            # Completed is a final state.
            elif current_status == 'COMPLETED':

                allowed_transitions = {
                    'COMPLETED'
                }

            else:
                return jsonify({
                    'message': (
                        f'The trek currently has status '
                        f'{current_status}. Staff cannot manage '
                        'this status.'
                    )
                }), 409

            if requested_status not in allowed_transitions:
                return jsonify({
                    'message': (
                        f'Invalid status transition from '
                        f'{current_status} to {requested_status}.'
                    )
                }), 400

        if 'available_slots' in data:

            if current_status not in {'OPEN', 'CLOSED'}:
                return jsonify({
                    'message': (
                        'Available slots cannot be changed '
                        'after a trek has started.'
                    )
                }), 400

            raw_slots = data['available_slots']

            if isinstance(raw_slots, bool):
                return jsonify({
                    'message': 'Available slots must be a whole number.'
                }), 400

            try:
                available_slots = int(raw_slots)

                if float(raw_slots) != available_slots:
                    raise ValueError

            except (TypeError, ValueError, OverflowError):
                return jsonify({
                    'message': 'Available slots must be a whole number.'
                }), 400

            if available_slots < 0:
                return jsonify({
                    'message': 'Available slots cannot be negative.'
                }), 400

            total_slots = int(trek.total_slots or 0)

            if available_slots > total_slots:
                return jsonify({
                    'message': (
                        f'Available slots cannot exceed '
                        f'total capacity ({total_slots}).'
                    )
                }), 400

            active_booking_statuses = (
                'BOOKED',
                'CONFIRMED'
            )

            booked_participants = (
                db.session.query(
                    func.coalesce(
                        func.sum(
                            func.coalesce(Booking.participants, 1)
                        ),
                        0
                    )
                )
                .filter(
                    Booking.trek_id == trek.id,
                    func.upper(
                        func.coalesce(Booking.status, '')
                    ).in_(active_booking_statuses)
                )
                .scalar()
            ) or 0

            booked_participants = int(booked_participants)

            if available_slots + booked_participants > total_slots:

                maximum_available = max(
                    total_slots - booked_participants,
                    0
                )

                return jsonify({
                    'message': (
                        f'There are already {booked_participants} '
                        f'booked participant(s). Available slots '
                        f'cannot exceed {maximum_available}.'
                    ),

                    'booked_participants': booked_participants,

                    'maximum_available_slots': maximum_available

                }), 409

            trek.available_slots = available_slots

        if 'status' in data:
            trek.status = requested_status

        try:

            db.session.commit()

        except Exception:

            db.session.rollback()

            return jsonify({
                'message': 'Could not save trek changes. Please try again.'
            }), 500

        updated_booking_stats = (
            db.session.query(
                func.count(
                    func.distinct(Booking.user_id)
                ).label('registered_users'),

                func.coalesce(
                    func.sum(
                        func.coalesce(Booking.participants, 1)
                    ),
                    0
                ).label('total_participants')

            )
            .filter(
                Booking.trek_id == trek.id,
                func.upper(
                    func.coalesce(Booking.status, '')
                ).in_(('BOOKED', 'CONFIRMED'))
            )
            .first()
        )


        return jsonify({

            'message': 'Trek updated successfully.',

            'trek': {
                'id': trek.id,
                'name': trek.name,
                'location': trek.location,
                'difficulty': trek.difficulty,
                'duration': trek.duration,

                'start_date': (
                    trek.start_date.isoformat()
                    if trek.start_date else None
                ),

                'end_date': (
                    trek.end_date.isoformat()
                    if trek.end_date else None
                ),

                'available_slots': int(trek.available_slots or 0),

                'total_slots': int(trek.total_slots or 0),

                'status': str(trek.status or '').upper(),

                'registered_users': int(
                    updated_booking_stats.registered_users or 0
                ),

                'total_participants': int(
                    updated_booking_stats.total_participants or 0
                )
            }

        }), 200
    


    @app.route('/staff/treks/<int:trek_id>/participants',methods=['GET'])
    @jwt_required()
    def staff_trek_participants(trek_id):
        staff = _get_participant_management_staff()

        if staff is None:
            return jsonify({
                'message': 'Active staff access is required.'
            }), 403

        # ---------------------------------------------------
        # 2. VERIFY TREK ASSIGNMENT
        # ---------------------------------------------------

        trek = Trek.query.filter_by(
            id=trek_id,
            assigned_staff_id=staff.id
        ).first()

        if trek is None:
            return jsonify({
                'message': 'Trek not found or not assigned to you.'
            }), 404

        # ---------------------------------------------------
        # 3. PAGINATION PARAMETERS
        # ---------------------------------------------------

        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)

        page = max(page or 1, 1)
        per_page = min(max(per_page or 10, 1), 50)

        # ---------------------------------------------------
        # 4. SEARCH AND STATUS FILTERS
        # ---------------------------------------------------

        search = request.args.get('search', '').strip()
        status = request.args.get('status', '').strip().upper()

        allowed_status_filters = {
            'ACTIVE',
            'BOOKED',
            'CONFIRMED',
            'CANCELLED',
            'COMPLETED'
        }

        if status and status not in allowed_status_filters:
            return jsonify({
                'message': 'Invalid booking status filter.'
            }), 400

        # ---------------------------------------------------
        # 5. BASE PARTICIPANT QUERY
        # ---------------------------------------------------

        participant_query = (
            Booking.query
            .join(
                User,
                Booking.user_id == User.id
            )
            .filter(
                Booking.trek_id == trek.id
            )
        )

        # ---------------------------------------------------
        # 6. SEARCH PARTICIPANTS
        # ---------------------------------------------------

        if search:

            search_pattern = f"%{search[:100]}%"

            participant_query = participant_query.filter(
                or_(
                    cast(Booking.id, String).ilike(search_pattern),

                    User.username.ilike(search_pattern),

                    User.email.ilike(search_pattern),

                    User.phone.ilike(search_pattern)
                )
            )

        # ---------------------------------------------------
        # 7. FILTER BOOKING STATUS
        # ---------------------------------------------------

        booking_status_expression = func.upper(
            func.coalesce(Booking.status, '')
        )

        if status == 'ACTIVE':

            participant_query = participant_query.filter(
                booking_status_expression.in_(
                    PARTICIPANT_ACTIVE_STATUSES
                )
            )

        elif status:

            participant_query = participant_query.filter(
                booking_status_expression == status
            )

        # ---------------------------------------------------
        # 8. SORT AND PAGINATE
        # ---------------------------------------------------

        participant_query = participant_query.order_by(
            Booking.booking_date.desc(),
            Booking.id.desc()
        )

        paginated_participants = participant_query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )

        # ---------------------------------------------------
        # 9. REGISTRATION STATISTICS
        # ---------------------------------------------------

        all_trek_bookings = Booking.query.filter_by(
            trek_id=trek.id
        )

        total_bookings = all_trek_bookings.count()

        active_bookings = (
            Booking.query
            .filter(
                Booking.trek_id == trek.id,
                booking_status_expression.in_(
                    PARTICIPANT_ACTIVE_STATUSES
                )
            )
            .count()
        )

        cancelled_bookings = (
            Booking.query
            .filter(
                Booking.trek_id == trek.id,
                booking_status_expression == 'CANCELLED'
            )
            .count()
        )

        registered_users = (
            db.session.query(
                func.count(
                    func.distinct(Booking.user_id)
                )
            )
            .filter(
                Booking.trek_id == trek.id,
                booking_status_expression.in_(
                    PARTICIPANT_ACTIVE_STATUSES
                )
            )
            .scalar()
        ) or 0

        total_participants = (
            db.session.query(
                func.coalesce(
                    func.sum(
                        func.coalesce(Booking.participants, 1)
                    ),
                    0
                )
            )
            .filter(
                Booking.trek_id == trek.id,
                booking_status_expression.in_(
                    PARTICIPANT_ACTIVE_STATUSES
                )
            )
            .scalar()
        ) or 0

        # ---------------------------------------------------
        # 10. CONVERT BOOKINGS INTO JSON
        # ---------------------------------------------------

        participants = []

        trek_status = str(trek.status or '').upper()

        for booking in paginated_participants.items:

            user = booking.user

            booking_status = str(
                booking.status or ''
            ).upper()

            is_active_booking = (
                booking_status in PARTICIPANT_ACTIVE_STATUSES
            )

            participants.append({

                'booking_id': booking.id,

                'user_id': booking.user_id,

                'username': user.username,

                'email': user.email,

                'phone': user.phone,

                'user_active': bool(user.is_active),

                'participants': max(
                    int(booking.participants or 1),
                    1
                ),

                'booking_date': (
                    booking.booking_date.isoformat()
                    if booking.booking_date else None
                ),

                'status': booking_status,

                'payment_status': str(
                    booking.payment_status or ''
                ).upper(),

                'can_cancel': (
                    is_active_booking
                    and trek_status in {'OPEN', 'CLOSED'}
                )

            })

        # ---------------------------------------------------
        # 11. FINAL RESPONSE
        # ---------------------------------------------------

        return jsonify({

            'message': 'Participants fetched successfully.',

            'trek': {
                'id': trek.id,
                'name': trek.name,
                'location': trek.location,
                'status': trek_status,

                'start_date': (
                    trek.start_date.isoformat()
                    if trek.start_date else None
                ),

                'end_date': (
                    trek.end_date.isoformat()
                    if trek.end_date else None
                )
            },

            'summary': {
                'total_bookings': total_bookings,
                'active_bookings': active_bookings,
                'cancelled_bookings': cancelled_bookings,
                'registered_users': int(registered_users),
                'total_participants': int(total_participants)
            },

            'participants': participants,

            'pagination': {
                'page': paginated_participants.page,
                'per_page': paginated_participants.per_page,
                'total': paginated_participants.total,
                'pages': max(paginated_participants.pages, 1)
            }

        }), 200

    @app.route('/staff/bookings/<int:booking_id>/cancel', methods=['PUT'])
    @jwt_required()
    def staff_cancel_participant_booking(booking_id):
        """
        Cancel an active participant registration.

        Rules:
        - Only assigned Staff can cancel.
        - Cancellation is allowed only before trek starts.
        - Booking record is retained.
        - Reserved slots are restored.
        """

        # ---------------------------------------------------
        # 1. VERIFY STAFF
        # ---------------------------------------------------

        staff = _get_participant_management_staff()

        if staff is None:
            return jsonify({
                'message': 'Active staff access is required.'
            }), 403

        # ---------------------------------------------------
        # 2. GET BOOKING
        # ---------------------------------------------------

        booking = db.session.get(
            Booking,
            booking_id
        )

        if booking is None:
            return jsonify({
                'message': 'Booking not found.'
            }), 404

        # ---------------------------------------------------
        # 3. VERIFY TREK ASSIGNMENT
        # ---------------------------------------------------

        trek = Trek.query.filter_by(
            id=booking.trek_id,
            assigned_staff_id=staff.id
        ).first()

        if trek is None:
            return jsonify({
                'message': 'This booking does not belong to your assigned treks.'
            }), 404

        # ---------------------------------------------------
        # 4. CHECK TREK STATUS
        # ---------------------------------------------------

        trek_status = str(
            trek.status or ''
        ).upper()

        if trek_status not in {'OPEN', 'CLOSED'}:
            return jsonify({
                'message': (
                    'Registrations cannot be cancelled '
                    'after the trek has started.'
                )
            }), 400

        # ---------------------------------------------------
        # 5. CHECK BOOKING STATUS
        # ---------------------------------------------------

        booking_status = str(
            booking.status or ''
        ).upper()

        if booking_status not in PARTICIPANT_ACTIVE_STATUSES:
            return jsonify({
                'message': (
                    'This registration is already cancelled '
                    'or is not active.'
                )
            }), 400

        # ---------------------------------------------------
        # 6. RESTORE AVAILABLE SLOTS
        # ---------------------------------------------------

        participants_to_restore = max(
            int(booking.participants or 1),
            1
        )

        current_available_slots = int(
            trek.available_slots or 0
        )

        total_slots = int(
            trek.total_slots or 0
        )

        new_available_slots = min(
            current_available_slots + participants_to_restore,
            total_slots
        )

        # ---------------------------------------------------
        # 7. UPDATE BOOKING AND TREK
        # ---------------------------------------------------

        booking.status = 'CANCELLED'

        trek.available_slots = new_available_slots

        try:

            db.session.commit()

        except Exception:

            db.session.rollback()

            current_app.logger.exception(
                'Staff participant cancellation failed. Booking ID: %s',
                booking_id
            )

            return jsonify({
                'message': 'Could not cancel registration. Please try again.'
            }), 500

        # The participant endpoint itself is not cached.
        # If the public trek list caches available_slots, invalidate
        # its existing cache key here using the same key as get_open_treks.

        return jsonify({

            'message': (
                'Registration cancelled successfully. '
                'Booking history has been preserved.'
            ),

            'booking_id': booking.id,

            'booking_status': booking.status,

            'available_slots': int(trek.available_slots)

        }), 200
    

    @app.route('/staff/profile', methods=['GET'])
    @jwt_required()
    def get_staff_profile():

        identity = get_jwt_identity()

        try:
            staff_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'message': 'Invalid staff authentication.'}), 401

        staff = User.query.filter(
            User.id == staff_id,
            User.role == 'STAFF',
            User.is_active.is_(True)
        ).first()

        if staff is None:
            return jsonify({'message': 'Active staff access is required.'}), 403

        return jsonify({
            'message': 'Staff profile fetched successfully.',
            'staff': {
                'id': staff.id,
                'username': staff.username,
                'email': staff.email,
                'phone': staff.phone,
                'role': staff.role,
                'is_active': bool(staff.is_active),
                'created_at': staff.created_at.isoformat() if staff.created_at else None
            }
        }), 200


    @app.route('/staff/profile', methods=['PUT'])
    @jwt_required()
    def update_staff_profile():

        # 1. Identify logged-in Staff
        identity = get_jwt_identity()

        try:
            staff_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'message': 'Invalid staff authentication.'}), 401

        staff = User.query.filter(
            User.id == staff_id,
            User.role == 'STAFF',
            User.is_active.is_(True)
        ).first()

        if staff is None:
            return jsonify({'message': 'Active staff access is required.'}), 403

        # 2. Validate request body
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not data:
            return jsonify({'message': 'Please provide profile details.'}), 400

        allowed_fields = {'username', 'email', 'phone'}

        if set(data.keys()) - allowed_fields:
            return jsonify({
                'message': 'Only username, email and phone can be updated.'
            }), 400

        # 3. Validate username
        username = staff.username

        if 'username' in data:
            if not isinstance(data['username'], str):
                return jsonify({'message': 'Username must be text.'}), 400

            username = data['username'].strip()

            if not username or len(username) > 80:
                return jsonify({
                    'message': 'Username must contain 1 to 80 characters.'
                }), 400

            duplicate_username = User.query.filter(
                User.id != staff.id,
                func.lower(User.username) == username.lower()
            ).first()

            if duplicate_username:
                return jsonify({'message': 'This username is already taken.'}), 409

        # 4. Validate email
        email = staff.email

        if 'email' in data:
            if not isinstance(data['email'], str):
                return jsonify({'message': 'Email must be text.'}), 400

            email = data['email'].strip().lower()

            email_pattern = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'

            if (
                not email
                or len(email) > 120
                or not re.fullmatch(email_pattern, email)
            ):
                return jsonify({'message': 'Please enter a valid email address.'}), 400

            duplicate_email = User.query.filter(
                User.id != staff.id,
                func.lower(User.email) == email
            ).first()

            if duplicate_email:
                return jsonify({'message': 'This email is already registered.'}), 409

        # 5. Validate phone
        phone = staff.phone

        if 'phone' in data:
            raw_phone = data['phone']

            if raw_phone is not None and not isinstance(raw_phone, str):
                return jsonify({'message': 'Phone number must be text.'}), 400

            phone = (raw_phone or '').strip()

            if len(phone) > 20:
                return jsonify({
                    'message': 'Phone number cannot exceed 20 characters.'
                }), 400

            phone = phone or None

        # 6. Apply changes only after all validations pass
        staff.username = username
        staff.email = email
        staff.phone = phone

        # 7. Save changes
        try:
            db.session.commit()

            return jsonify({
                'message': 'Profile updated successfully.',
                'staff': {
                    'id': staff.id,
                    'username': staff.username,
                    'email': staff.email,
                    'phone': staff.phone,
                    'role': staff.role,
                    'is_active': bool(staff.is_active),
                    'created_at': staff.created_at.isoformat() if staff.created_at else None
                }
            }), 200

        except Exception:
            db.session.rollback()

            current_app.logger.exception(
                'Staff profile update failed for staff_id=%s',
                staff_id
            )

            return jsonify({
                'message': 'Could not update profile. Please try again.'
            }), 500
    
    @app.route('/user/export-history', methods=['POST'])
    @user_required
    def request_booking_history_export():

        from application.tasks import export_booking_history

        try:
            user_id = int(get_jwt_identity())

        except (TypeError, ValueError):

            return jsonify({
                "message": "Invalid user identity"
            }), 401

        user = db.session.get(User, user_id)

        if (
            user is None
            or user.role != "USER"
            or not user.is_active
        ):

            return jsonify({
                "message": "Active user access required"
            }), 403

        task = export_booking_history.delay(user.id)

        return jsonify({

            "message": (
                "Your booking history export has been queued. "
                "You will receive the CSV through email."
            ),

            "task_id": task.id

        }), 202