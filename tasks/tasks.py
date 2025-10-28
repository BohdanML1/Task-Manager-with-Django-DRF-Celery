from celery import shared_task
# from django.core.mail import send_mail
from django.utils import timezone
from .models import Task

@shared_task
def send_task_reminders():
    now = timezone.now()
    tasks = Task.objects.filter(completed=False, due_date__gte=now)
    for task in tasks:
        # Для демонстрації в логах замість реального email
        print(f"[REMINDER] Завдання: '{task.title}' користувачу {task.user.username}. Дедлайн: {task.due_date}")
