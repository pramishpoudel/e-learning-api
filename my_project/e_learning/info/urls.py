from django.urls import path,include
from . import views

urlpatterns = [
     
    path('login/', views.UserInfoViewSet.as_view({'post': 'login'}), name='login'),
    path('logout/', views.UserInfoViewSet.as_view({'post': 'logout'}), name='logout'),
    path('user-info/', views.UInfoViewSet.as_view({'post': 'create'}), name='user-info'),
]