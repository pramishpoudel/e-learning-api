from .models import UserInfo
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
# class UserInfoSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = UserInfo
#         fields = ['username', 'email', 'password', 'address', 'phone_number']

class UserInfoSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    class Meta:
        model = UserInfo
        fields = ("username", "email", "password", "address", "phone_number", "role")

    def validate_email(self, value):
        if UserInfo.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value

    def validate_username(self, value):
        if UserInfo.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value

    def validate_phone_number(self, value):
        if value and UserInfo.objects.filter(phone_number=value).exists():
            raise serializers.ValidationError("Phone number already exists.")
        return value

    def validate(self, data):
        role = data.get('role')
        phone = data.get('phone_number')

        allowed_roles = ['student', 'instructor', 'admin']

        if role not in allowed_roles:
            raise serializers.ValidationError(
                "Role must be student, instructor, or admin."
            )

        if role != 'admin' and not phone:
            raise serializers.ValidationError(
                {"phone_number": "Phone number is required for non-admin users."}
            )

        return data

    def create(self, validated_data):
        password = validated_data.pop("password")

        user = UserInfo(**validated_data)
        user.set_password(password)
        user.save()

        return user