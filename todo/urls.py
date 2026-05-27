from django.urls import path
from . import views

# =============================================
# URL -> View connection
# User enna URL hit pannanga -> enna view call aaganum
# =============================================

urlpatterns = [
    path('',               views.task_list,   name='task_list'),    # Home
    path('add/',           views.add_task,    name='add_task'),     # Add task
    path('toggle/<int:pk>/', views.toggle_task, name='toggle_task'), # Done/Undone
    path('delete/<int:pk>/', views.delete_task, name='delete_task'), # Delete
]
