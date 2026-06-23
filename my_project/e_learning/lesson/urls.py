from django.urls import path 
from . import views

urlpatterns = [
    path('lessons/', views.LessonListView.as_view({'get': 'list'}), name='lesson-list'),
]