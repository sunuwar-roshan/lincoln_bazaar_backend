from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework import generics, permissions
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import RegisterSerializer, UserSerializer
# Create your views here.
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permissions_classes = [permissions.AllowAny]
    
class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permissions_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user
    
# Login by email instead of Django's Defaut user name field
class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'email'
    
    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        
        # username == email since that's how we register users
        user = authenticate(username = email, password = password)
        
        if user is None:
            raise serializers.ValidationError('No active account found with the given credentials')
        
        refresh = self.get_token(user)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
    
class EmailTokenObtainPairView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer
