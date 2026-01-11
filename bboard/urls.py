from django.urls import path

from bboard.views import index, BbCreateView, BbRubricBbsView, BbDetailView, BbEditView, \
    BbDeleteView
from .views import BbListView

app_name = 'bboard'

urlpatterns = [
    path('', BbListView.as_view(), name='index'),
    path('add/', BbCreateView.as_view(), name='add'),
    # path('add/', CreateView.as_view(model=Bb,
    #                                   template_name='create.html')),
    # path('add/', add_and_save, name='add'),

    # path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),
    path('edit/<int:pk>/', BbEditView.as_view(), name='edit'),
    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),

    path('', index, name='index'),
]
