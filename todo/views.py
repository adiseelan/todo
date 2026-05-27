from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# =============================================
# View = User request receive pannitu response return pannum
# =============================================

def task_list(request):
    """Home page - all tasks show"""
    tasks = Task.objects.all()   # DB-la irukka all tasks get panrom
    return render(request, 'todo/index.html', {'tasks': tasks})


def add_task(request):
    """New task add panrom"""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:  # Empty-ah irundha add pannama
            Task.objects.create(title=title)
    return redirect('task_list')   # Home page-ku redirect


def toggle_task(request, pk):
    """Task complete / incomplete toggle"""
    task = get_object_or_404(Task, pk=pk)
    task.done = not task.done   # True -> False, False -> True
    task.save()
    return redirect('task_list')


def delete_task(request, pk):
    """Task delete"""
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')
