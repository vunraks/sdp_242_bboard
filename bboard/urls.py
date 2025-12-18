from django.urls import path
from bboard.views import BbListView, BbRubricBbsView, BbCreateView, BbDetailView, BbEditView, BbDeleteView

app_name = 'bboard'

urlpatterns = [

    path('', BbListView.as_view(), name='index'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('add/', BbCreateView.as_view(), name='add'),

    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),

    path('edit/<int:pk>/', BbEditView.as_view(), name='edit'),

    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),
]
