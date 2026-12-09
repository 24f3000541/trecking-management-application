import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = "trekmate_secret_key"
    JWT_SECRET_KEY = "trekmate_jwt_secret"

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
        BASE_DIR,
        "..",
        "instance",
        "trekmate.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # MailHog SMTP configuration
    MAIL_SERVER = "localhost"
    MAIL_PORT = 1025
    MAIL_USERNAME = None
    MAIL_PASSWORD = None
    MAIL_USE_TLS = False
    MAIL_USE_SSL = False
    MAIL_DEFAULT_SENDER = "admin@trekmate.com"

    # Redis configuration
    REDIS_HOST = "localhost"
    REDIS_PORT = 6379
    REDIS_CACHE_DB = 1

    # Celery configuration
    CELERY_BROKER_URL = "redis://localhost:6379/2"
    CELERY_RESULT_BACKEND = "redis://localhost:6379/3"