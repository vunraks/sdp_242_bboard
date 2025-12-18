# from django.urls import path
# from bboard.views import index, by_rubric, BbCreateView, add, add_and_save
#
# app_name = 'bboard'
#
# urlpatterns = [
#     # path('add/', BbCreateView.as_view(), name='add'),
#     path('add/', add_and_save, name='add'),
#
#     path('<int:rubric_id>/', by_rubric, name='by_rubric'),
#     path('', index, name='index'),
# ]


# 14
from django.urls import path
from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='list'),
    path('add/', views.task_add, name='add'),
    path('<int:id>/', views.task_detail, name='detail'),
    path('<int:id>/delete/', views.task_delete, name='delete'),
    path('<int:id>/edit/', views.task_edit, name='edit'),
]
