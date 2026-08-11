from django.contrib.auth.models import User
from rest_framework import serializers

from .models import StudentProfile

class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, min_length=6)
    full_name = serializers.CharField(write_only=True)
    phone = serializers.CharField(write_only=True, required=False, allow_blank=True)
    department = serializers.CharField(write_only=True, required=False, allow_blank=True)
    semester = serializers.CharField(write_only=True, required=False, allow_blank=True)
    
    
    class Meta: 
        model = User
        fields = ['email', 'password', 'full_name', 'phone', 'department', 'semester']    
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value
    
    def create(self, validated_data):
        print("VALIDATED DATA: ",validated_data)
        full_name = validated_data.pop('full_name')
        phone = validated_data.pop('phone', '')
        department = validated_data.pop('department', '')
        semester = validated_data.pop('semester', '')
        
        user = User.objects.create_user(
            username = validated_data['email'],
            email = validated_data['email'],
            password = validated_data['password'],
            first_name = full_name,
        )
        
        StudentProfile.objects.create(user=user, phone=phone, department=department, semester=semester)
        return user

class UserSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source='profile.phone', read_only=True)
    department = serializers.CharField(source='profile.department', read_only=True)
    semester = serializers.CharField(source='profile.semester', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'phone', 'department', 'semester']
        
        