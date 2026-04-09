from rest_framework import serializers

from .models import Permission, Role, RolePermission, UserRole


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ("id", "name", "description")

    def validate_name(self, value):
        if Role.objects.filter(name=value).exists():
            raise serializers.ValidationError(
                "Роль с таким именем уже существует"
            )
        return value


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ("id", "resource", "action")

    def validate(self, data):
        if Permission.objects.filter(
            resource=data["resource"],
            action=data["action"]
        ).exists():
            raise serializers.ValidationError(
                "Разрешение с такими параметрами уже существует."
            )
        return data


class AssignRoleSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    role_id = serializers.IntegerField()

    def validate(self, data):
        if UserRole.objects.filter(
            user_id=data["user_id"],
            role_id=data["role_id"]
        ).exists():
            raise serializers.ValidationError(
                "Пользователь уже имеет эту роль"
            )
        return data


class AssignPermissionSerializer(serializers.Serializer):
    role_id = serializers.IntegerField()
    permission_id = serializers.IntegerField()

    def validate(self, data):
        if RolePermission.objects.filter(
            role_id=data["role_id"],
            permission_id=data["permission_id"]
        ).exists():
            raise serializers.ValidationError(
                "Роль уже имеет это разрешение"
            )
        return data
