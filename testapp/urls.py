from django.urls import path, re_path
from .views import (
    get_all_tasks,
    get_task_by_id,
    create_task,
    update_task,
    delete_task,
)

urlpatterns = [
    path('tasks/', get_all_tasks, name='tasks_list'),
    path('tasks/<int:task_id>/', get_task_by_id, name='task_detail'),
    path('tasks/add/', create_task, name='task_add'),
    path('tasks/<int:task_id>/update/', update_task, name='task_update'),
    path('tasks/<int:task_id>/delete/', delete_task, name='task_delete'),
]
