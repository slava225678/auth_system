from django.contrib import admin

from .models import Permission, Role, RolePermission, UserRole

admin.site.register(Role)
admin.site.register(Permission)
admin.site.register(RolePermission)
admin.site.register(UserRole)
