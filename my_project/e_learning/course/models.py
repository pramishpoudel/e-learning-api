from django.db import models
from info.models import UserInfo
# Create your models here.
class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255)
    category_slug = models.SlugField(unique=True)

    def __str__(self):
        return self.category_name


class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_title = models.CharField(max_length=255)
    course_slug = models.SlugField(unique=True)
    instructor_id = models.ForeignKey(UserInfo, on_delete=models.CASCADE, related_name='instructor_courses', limit_choices_to={'role': 'instructor'})
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE)
    course_price = models.DecimalField(max_digits=10, decimal_places=2)
    course_level = models.CharField(max_length=50)
    
    def __str__(self):
        return self.course_title
    

class Module(models.Model):
    module_id = models.AutoField(primary_key=True)
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE)
    module_title = models.CharField(max_length=255)
    module_description = models.TextField()

