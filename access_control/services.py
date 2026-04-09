from .models import RolePermission, UserRole


def user_has_permission(user, resource: str, action: str) -> bool:
    """
    Проверяет, имеет ли пользователь доступ к ресурсу.
    """

    roles = UserRole.objects.filter(
        user=user
    ).values_list("role_id", flat=True)
    if not roles:
        return False

    permissions = RolePermission.objects.filter(
        role_id__in=roles,
        permission__resource=resource,
        permission__action=action,
    )
    return permissions.exists()
