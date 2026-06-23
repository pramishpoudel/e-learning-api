from .models import Category, Course, Module
from rest_framework import serializers

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_id', 'category_name', 'category_slug']
    
     

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_id', 'course_title', 'course_slug', 'instructor_id', 'category_id', 'course_price', 'course_level']

     

class ModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Module
        fields = ['module_id', 'course_id', 'module_title', 'module_description']