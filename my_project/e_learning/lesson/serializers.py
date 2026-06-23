from .models import Lesson
from rest_framework import serializers



class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['lesson_id', 'module_id', 'title', 'content', 'video_url']