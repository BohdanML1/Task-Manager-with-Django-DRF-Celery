import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')

app = Celery('taskmanager')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'send-task-reminders-every-10-minutes': {
        'task': 'tasks.tasks.send_task_reminders',
        'schedule': crontab(minute='*/10'),  # для демонстрації кожні 10 хв
    },
}

