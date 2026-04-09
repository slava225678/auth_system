from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL


class Role(models.Model):
    """
    Модель роли, которая может быть назначена
    пользователю и иметь связанные разрешения.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Permission(models.Model):
    """
    Модель разрешения, которое может быть связано с ролью.
    Каждое разрешение определяет действие, которое может быть
    выполнено над ресурсом (например, "read" для "mock_reports").
    """
    resource = models.CharField(max_length=100)
    action = models.CharField(max_length=50)

    class Meta:
        unique_together = ("resource", "action")

    def __str__(self):
        return f"{self.resource}:{self.action}"


class RolePermission(models.Model):
    """
    Промежуточная модель для связи
    многие-ко-многим между ролями и разрешениями.
    """
    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="role_permissions",
    )
    permission = models.ForeignKey(
        Permission,
        on_delete=models.CASCADE,
        related_name="permission_roles",
    )

    class Meta:
        unique_together = ("role", "permission")

    def __str__(self):
        return f"{self.role} -> {self.permission}"


class UserRole(models.Model):
    """
    Промежуточная модель для связи
    многие-ко-многим между пользователями и ролями.
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_roles",
    )
    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="role_users",
    )

    class Meta:
        unique_together = ("user", "role")

    def __str__(self):
        return f"{self.user} -> {self.role}"
