from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('task_creation', views.task_creation, name='task_creation'),
    path("todoList", views.todoList, name="todoList"),
    path('view_todo/', views.todoList, name='view_todo'), 
    path("edit_todo/<int:todo_id>", views.edit_todo, name="edit_todo"),
]



