from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet)
router.register(r'courses', views.CourseViewSet)
router.register(r'modules', views.ModuleViewSet)
urlpatterns = [
    path('', include(router.urls)),
]
# urlpatterns = [
           
#            path('categories/', views.CategoryViewSet.as_view({'get': 'list', 'post': 'create'}), name='category-list'),
#            path('categories/<int:pk>/', views.CategoryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='category-detail'),
#            path('courses/', views.CourseViewSet.as_view({'get': 'list', 'post': 'create'}), name='course-list'),
#            path('courses/<int:pk>/', views.CourseViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='course-detail'),
#            path('modules/', views.ModuleViewSet.as_view({'get': 'list', 'post': 'create'}), name='module-list'),
#            path('modules/<int:pk>/', views.ModuleViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='module-detail'),
#      ]
