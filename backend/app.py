from flask import Flask
from flask_cors import CORS
from application.config import Config
from application.database import db
from application import models
from application.models import User
from werkzeug.security import generate_password_hash
from application import controllers
from application.controllers import register_routes
from flask_jwt_extended import JWTManager
from flask_mail import Mail

import redis

app = Flask(__name__)

app.config.from_object(Config)

CORS(
    app,
    resources={r"/*": {"origins": "*"}},
    allow_headers=["Content-Type", "Authorization"],
    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
)

db.init_app(app)

mail = Mail(app)

jwt = JWTManager(app)

register_routes(app)

with app.app_context():
    db.create_all()
    admin=User.query.filter_by(role='ADMIN').first()
    if not admin:
        admin=User(
            username='admin',
            email='admin@trekmate.com',
            password=generate_password_hash('admin123'),
            role='ADMIN'
        )
        db.session.add(admin)
        db.session.commit()
        print('Default admin user created')
    else:
        print('Admin user already exists')


@app.route("/")
def home():
    return "Welcome to TrekMate Backend"

if __name__ == "__main__":
    app.run(debug=True,port=5001)