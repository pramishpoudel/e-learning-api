from django.shortcuts import render
from .models import Enrollment
from .serializers import EnrollmentSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
# Create your views here.
class EnrollmentListCreateView(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [AllowAny]  # Only authenticated users can access this viewset