from django.db import models
from info.models import UserInfo
from course.models import Course
# Create your models here.
class Enrollment(models.Model):
    enrollment_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(UserInfo, on_delete=models.CASCADE, related_name='enrollments', limit_choices_to={'role': 'student'})
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enrollment {self.enrollment_id} - User {self.user_id} in Course {self.course_id}"
