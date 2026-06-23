from django.shortcuts import render
from rest_framework import viewsets,status
from .models import UserInfo
from  .serializers import UserInfoSerializer
from rest_framework.response import Response
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
# Create your views here.
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated

class UserInfoViewSet(viewsets.ViewSet):
     
    @action(detail=False, methods=['post'],permission_classes=[AllowAny])
    def login(self, request):
        # Implement login logic here
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return Response({'message': 'Login successful'})
        return Response({'message': 'Invalid credentials'}, status=400)
     
    @action(detail=False, methods=['post'],permission_classes=[IsAuthenticated])
    def logout(self, request):
        # Implement logout logic here
        request.user.auth_token.delete()  # If using  authentication token
        auth_logout(request)
        return Response({'message': 'Logout successful'})

class UInfoViewSet(viewsets.ModelViewSet):
    queryset = UserInfo.objects.all()
    serializer_class = UserInfoSerializer
    permission_classes = [AllowAny]  # Allow any user to access this viewset

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)