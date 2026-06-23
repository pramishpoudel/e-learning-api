from .models import Enrollment
from rest_framework import serializers


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = [ 'user_id', 'course_id', 'enrollment_date']