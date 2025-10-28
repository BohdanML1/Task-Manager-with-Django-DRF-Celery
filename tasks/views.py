from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from datetime import timedelta

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by('due_date')
    now = timezone.now()
    upcoming_threshold = now + timedelta(days=1)  # задачі, що дедлайн менше ніж через 1 день
    upcoming_tasks = tasks.filter(completed=False, due_date__lte=upcoming_threshold)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'upcoming_tasks': upcoming_tasks,
    })

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})
