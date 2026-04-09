from rest_framework.exceptions import NotAuthenticated, PermissionDenied
from rest_framework.permissions import BasePermission

from .services import user_has_permission


class HasPermission(BasePermission):
    """
    Базовый класс для проверки наличия определенного
    разрешения у пользователя.
    """

    resource = None
    action = None

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            raise NotAuthenticated("Аутентификация не выполнена")

        if not self.resource or not self.action:
            raise PermissionDenied(
                "Недостаточно данных для проверки разрешения"
            )

        allowed = user_has_permission(
            request.user,
            self.resource,
            self.action,
        )

        if not allowed:
            raise PermissionDenied("Доступ запрещен")

        return True


class ReadMockReportsPermission(HasPermission):
    resource = "mock_reports"
    action = "read"


class ReadMockOrdersPermission(HasPermission):
    resource = "mock_orders"
    action = "read"


class IsAdminPermission(HasPermission):
    resource = "users"
    action = "delete"
