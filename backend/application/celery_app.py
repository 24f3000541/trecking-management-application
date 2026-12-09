from celery import Celery
from celery.schedules import crontab
from application.config import Config


celery = Celery(
    "trekmate",
    broker=Config.CELERY_BROKER_URL,
    backend=Config.CELERY_RESULT_BACKEND,
    include=["application.tasks"]
)


celery.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=True,

    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],

    result_expires=86400,

    broker_connection_retry_on_startup=True,

    beat_schedule={

        "daily-trek-reminders": {
            "task": "application.tasks.daily_reminder",
            "schedule": crontab(
                minute=0,
                hour=8
            )
        },

        "monthly-activity-report": {
            "task": "application.tasks.monthly_activity_report",
            "schedule": crontab(
                minute=0,
                hour=9,
                day_of_month=1
            )
        }

    }
)