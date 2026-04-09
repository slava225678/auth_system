from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from .managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    # Используем email в качестве уникального
    # идентификатора для аутентификации - логина
    email = models.EmailField(
        unique=True,
        error_messages={
            "required": "Email обязателен.",
            "invalid": "Введите корректный email.",
            "unique": "Пользователь с таким email уже существует.",
        }
    )

    first_name = models.CharField(
        max_length=150,
        error_messages={
            "required": "Имя обязательно.",
            "max_length": "Имя не может быть длиннее 150 символов."
        }
    )
    last_name = models.CharField(
        max_length=150,
        error_messages={
            "required": "Фамилия обязательна.",
            "max_length": "Фамилия не может быть длиннее 150 символов."
        }
    )
    middle_name = models.CharField(
        max_length=150,
        blank=True,
        error_messages={
            "max_length": "Отчество не может быть длиннее 150 символов."
        }
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    def __str__(self):
        return self.email
