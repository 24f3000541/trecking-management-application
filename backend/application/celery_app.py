from celery import Celery
from celery.schedules import crontab

celery = Celery(
    'trekmate',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0',
    include=['application.tasks']
)

celery.conf.beat_schedule = {
    "daily_reminder": {
        "task":"application.tasks.daily_reminder",
        "schedule": crontab("*"),
    },
    "monthly_activity_report": {
        "task":"application.tasks.monthly_activity_report",
        "schedule": crontab(minute="*")
    }
}

