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
import json
import redis
import math
from datetime import date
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

       
    @app.route('/admin/staff',methods=['POST'])
    @admin_required
    def create_staff():
        data=request.get_json()
        username=data.get('username')
        email=data.get('email')
        password=data.get('password')
        phone=data.get('phone')

        if not username or not email or not password:
            return jsonify({'message':"Username, email and password are required"}),400
        existing_user=User.query.filter((User.username==username) | (User.email==email)).first()
        if existing_user:
            return jsonify({'message':"Username or email already exists"}),409
        staff=User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            phone=phone,
            role='STAFF'
        )
        db.session.add(staff)
        db.session.commit()
        return jsonify({'message':"Staff user created successfully"}),201
    
    @app.route('/admin/staff',methods=['GET'])
    @admin_required
    def get_all_staff():
        staff_members=User.query.filter_by(role='STAFF').all()
        staff_list=[]
        for staff in staff_members:
            staff_list.append({
                "id":staff.id,
                "username":staff.username,
                "email":staff.email,
                "phone":staff.phone,
                "is_active":staff.is_active
            })
        return jsonify(staff_list),200
    
    @app.route('/admin/staff/<int:staff_id>',methods=['PUT'])
    @admin_required
    def edit_staff(staff_id):
        data=request.get_json()
        username=data.get('username')
        email=data.get('email')
        phone=data.get('phone')
        this_user=User.query.filter_by(id=staff_id).first()
        if not this_user:
            return jsonify({"message":"User deos not exist"}),404
        if this_user.role != "STAFF":
            return jsonify({"message":"Invalid staff ID"}),404
        
        existing_user=User.query.filter(((User.email==email) | (User.username==username)) & (User.id != staff_id)).first()
        if existing_user:
            return jsonify({'message':'username or email belong to another user'}),409
        if username:
                this_user.username = username
        if email:
            this_user.email = email
        if phone:
            this_user.phone = phone
        db.session.commit()
        return jsonify({"message":"Staff updated succesfully"})
        
    @app.route("/admin/staff/<int:staff_id>/status" , methods=['PATCH'])
    @admin_required
    def update_status(staff_id):
        data=request.get_json()
        if not this_user:
            return jsonify({
                "message":"Staff not found"
            }),404
        if this_user.role != "STAFF":
            return jsonify({
                "message":"Invalid staff ID"
            }),404
        this_user=User.query.filter_by(id==staff_id).first()
        this_user.is_active=not this_user.is_active
        db.session.commit()
        return jsonify({
            "message": "Staff status updated successfully",
            "is_active": this_user.is_active
        }), 200           
    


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

        # Update the existing database object.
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
    
    @app.route('/admin/treks/<int:trek_id>/assign_staff',methods=['PATCH'])
    @admin_required
    def assign_staff(trek_id):
        data=request.get_json()
        staff_id=data.get('staff_id')
        trek=Trek.query.filter_by(id=trek_id).first()
        if not trek:
            return jsonify({
                'message':"Trek not found"
            }),404
        if not staff_id:
            return jsonify({
                "message":"Staff ID is required"
            }),400
        staff=User.query.filter_by(id=staff_id,role='STAFF').first()
        if not staff:
            return jsonify({
                'message':"Staff not found"
            }),404
        trek.assigned_staff_id=staff.id
        db.session.commit()
        return jsonify({
            "message":"Staff assigned to trek successfully",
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
                "start_date":trek.start_date.strftime("%Y-%m-%d"),
                "end_date":trek.end_date.strftime("%Y-%m-%d"),
                "assigned_staff":trek.staff.username if trek.staff else None
            }
        }),200
    
    @app.route('/admin/treks/<int:trek_id>/status',methods=['PATCH'])
    @admin_required
    def update_trek_status(trek_id):
        data=request.get_json()
        status=data.get('status') if data else None
        if not status:
            return jsonify({
                "message":"Status is required"
            }),400
        trek=Trek.query.filter_by(id=trek_id).first()
        if not trek:
            return jsonify({    
                "message":"Trek not found"
            }),404
        if status not in ['OPEN','CLOSED']:
            return jsonify({
                "message":"Invalid status. Must be 'OPEN' or 'CLOSED'"
            }),400
        trek.status=status
        db.session.commit()
        redis_client.delete("open_treks")
        return jsonify({
            "message":"Trek status updated successfully",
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
                "start_date":trek.start_date.strftime("%Y-%m-%d"),
                "end_date":trek.end_date.strftime("%Y-%m-%d"),
                "status":trek.status
            }
        }),200
    
    @app.route('/admin/treks/search',methods=['GET'])
    @admin_required
    def search_treks():
        query=request.args.get('query')
        if not query:
            return jsonify({
                "message":"Query parameter is required"
            }),400
        treks=Trek.query.filter(
            or_(
                Trek.name.ilike(f"%{query}%"),
                Trek.location.ilike(f"%{query}%"),
                Trek.difficulty.ilike(f"%{query}%")
            )
        ).all()

        trek_list=[]
        for trek in treks:
            trek_list.append({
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
                "start_date":trek.start_date.strftime("%Y-%m-%d"),
                "end_date":trek.end_date.strftime("%Y-%m-%d"),
                "status":trek.status
            })
        return jsonify(trek_list),200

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

    @app.route('/staff/treks',methods=['GET'])
    @staff_required
    def get_assigned_treks():
        staff_id=int(get_jwt_identity())
        treks=Trek.query.filter_by(assigned_staff_id=staff_id).all()
        trek_list=[]
        registered_users=sum(
            booking.participants for trek in treks for booking in trek.bookings if booking.status=="BOOKED"
        )
        for trek in treks:
            trek_list.append({
                "id":trek.id,
                "name":trek.name,
                "location":trek.location,
                "difficulty":trek.difficulty,
                "duration":trek.duration,
                "total_slots":trek.total_slots,
                "available_slots":trek.available_slots,
                "price":trek.price,
                "image":trek.image,
                'registered_users':registered_users,
                "description":trek.description,
                "start_date":trek.start_date.strftime("%Y-%m-%d"),
                "end_date":trek.end_date.strftime("%Y-%m-%d"),
                "status":trek.status
            })
        return jsonify(trek_list),200
    
    @app.route('/staff/treks/<int:trek_id>/participants',methods=['GET'])
    @staff_required
    def get_trek_participants(trek_id):
        staff_id=int(get_jwt_identity())
        trek=Trek.query.filter_by(id=trek_id,assigned_staff_id=staff_id).first()
        if not trek:
            return jsonify({
                "message":"Trek not found or not assigned to you"
            }),404
        participants=[]
        for booking in trek.bookings:
            if booking.status=="BOOKED":
                participants.append({
                    "user_id":booking.user.id,
                    "username":booking.user.username,
                    "email":booking.user.email,
                    "phone":booking.user.phone,
                    "participants":booking.participants,
                    "total_amount":booking.total_amount,
                    "status":booking.status,
                    "payment_status":booking.payment_status,
                    "booking_date":booking.booking_date.strftime("%Y-%m-%d %H:%M:%S")
                })
        return jsonify(participants),200
    
    @app.route('/staff/treks/<int:trek_id>/slots', methods=['PATCH'])
    @staff_required
    def update_trek_slots(trek_id):

        staff_id = int(get_jwt_identity())

        trek = Trek.query.filter_by(
            id=trek_id,
            assigned_staff_id=staff_id
        ).first()

        if not trek:
            return jsonify({
                "message": "Trek not found or not assigned to you"
            }), 404

        data = request.get_json()
        total_slots = data.get('total_slots')

        if total_slots is None:
            return jsonify({
                "message": "Total slots is required"
            }), 400

        if not isinstance(total_slots, int) or total_slots < 1:
            return jsonify({
                "message": "Total slots must be a positive integer"
            }), 400

        booked = trek.total_slots - trek.available_slots

        if total_slots < booked:
            return jsonify({
                "message": "Total slots cannot be less than already booked participants"
            }), 400

        trek.total_slots = total_slots
        trek.available_slots = total_slots - booked

        db.session.commit()

        return jsonify({
            "message": "Trek slots updated successfully",
            "trek": {
                "id": trek.id,
                "name": trek.name,
                "total_slots": trek.total_slots,
                "available_slots": trek.available_slots
            }
        }), 200

    @app.route('/staff/treks/<int:trek_id>/start', methods=['PATCH'])
    @staff_required
    def start_trek(trek_id):

        staff_id = int(get_jwt_identity())

        trek = Trek.query.filter_by(
            id=trek_id,
            assigned_staff_id=staff_id
        ).first()

        if not trek:
            return jsonify({
                "message": "Trek not found or not assigned to you"
            }), 404

        if trek.status != "OPEN":
            return jsonify({
                "message": "Only an OPEN trek can be started"
            }), 400

        trek.status = "STARTED"

        db.session.commit()

        return jsonify({
            "message": "Trek started successfully",
            "trek": {
                "id": trek.id,
                "name": trek.name,
                "status": trek.status
            }
        }), 200

    @app.route('/staff/treks/<int:trek_id>/complete', methods=['PATCH'])
    @staff_required
    def complete_trek(trek_id):

        staff_id = int(get_jwt_identity())

        trek = Trek.query.filter_by(
            id=trek_id,
            assigned_staff_id=staff_id
        ).first()

        if not trek:
            return jsonify({
                "message": "Trek not found or not assigned to you"
            }), 404

        if trek.status != "STARTED":
            return jsonify({
                "message": "Only a STARTED trek can be completed"
            }), 400

        trek.status = "COMPLETED"

        db.session.commit()

        return jsonify({
            "message": "Trek completed successfully",
            "trek": {
                "id": trek.id,
                "name": trek.name,
                "status": trek.status
            }
        }), 200
    
    @app.route('/user/history/export', methods=['POST'])
    @user_required
    def export_history():

        user_id = int(get_jwt_identity())

        task = export_booking_history.delay(user_id)

        return jsonify({
            "message": "Booking history export started",
            "task_id": task.id
        }), 202