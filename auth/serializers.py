from django.contrib.auth import get_user_model
from rest_framework import serializers

from auth.services import register_user

User = get_user_model()


class RegisterSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    password_repeat = serializers.CharField(write_only=True)

    first_name = serializers.CharField()
    last_name = serializers.CharField()
    middle_name = serializers.CharField(required=False, allow_blank=True)

    def validate_email(self, value):
        """Проверка email на существование (включая мягко удаленных)"""
        email = value.lower().strip()
        existing_user = User.objects.filter(email=email).first()
        if existing_user:
            if not existing_user.is_active:
                raise serializers.ValidationError(
                    "Этот email был удален."
                    "Повторное использование невозможно."
                )
            else:
                raise serializers.ValidationError(
                    "Пользователь с таким email уже существует."
                )

        return email

    def validate(self, data):
        if data["password"] != data["password_repeat"]:
            raise serializers.ValidationError("Пароли не совпадают")
        return data

    def create(self, validated_data):
        validated_data.pop("password_repeat")
        user = register_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
