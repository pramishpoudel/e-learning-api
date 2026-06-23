from django.shortcuts import render
from rest_framework import viewsets
from  .models import Lesson
from  .serializers import LessonSerializer
from rest_framework.permissions import AllowAny,IsAuthenticated
# Create your views here.
class LessonListView(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [AllowAny]  # Only authenticated users can access this viewset
