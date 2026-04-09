from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Permission, Role, RolePermission, UserRole
from .permissions import IsAdminPermission
from .serializers import (AssignPermissionSerializer, AssignRoleSerializer,
                          PermissionSerializer, RoleSerializer)


class RoleListCreateView(APIView):
    """
    Получает список всех ролей в системе или создает новую роль.
    """

    permission_classes = [IsAdminPermission]

    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        role = serializer.save()
        return Response(
            RoleSerializer(role).data,
            status=status.HTTP_201_CREATED,
        )


class PermissionListView(APIView):
    """
    Получает список всех разрешений в системе.
    """

    permission_classes = [IsAdminPermission]

    def get(self, request):
        permissions = Permission.objects.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)


class AssignRoleView(APIView):
    """
    Назначает роль пользователю.
    Ожидает в теле запроса user_id и role_id.
    """

    permission_classes = [IsAdminPermission]

    def post(self, request):
        serializer = AssignRoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        UserRole.objects.create(
            user_id=serializer.validated_data["user_id"],  # type: ignore
            role_id=serializer.validated_data["role_id"],  # type: ignore
        )
        return Response({"status": "Роль назначена"})


class AssignPermissionView(APIView):
    """
    Назначает разрешение роли.
    """

    permission_classes = [IsAdminPermission]

    def post(self, request):
        serializer = AssignPermissionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        RolePermission.objects.create(
            role_id=serializer.validated_data["role_id"],  # type: ignore
            permission_id=serializer.validated_data[  # type: ignore
                "permission_id"
            ],
        )
        return Response({"status": "Разрешение назначено"})
