from django.urls import path

from access_control.views import (AssignPermissionView, AssignRoleView,
                                  PermissionListView, RoleListCreateView)
from auth.views import LoginView, LogoutView, RegisterView
from mock_resources.views import MockOrdersView, MockReportsView
from users.views import MeView

urlpatterns = [

    path("auth/register", RegisterView.as_view()),
    path("auth/login", LoginView.as_view()),
    path("auth/logout", LogoutView.as_view()),

    path("users/me", MeView.as_view()),

    path("mock/reports", MockReportsView.as_view()),
    path("mock/orders", MockOrdersView.as_view()),

    path("access/roles", RoleListCreateView.as_view()),
    path("access/permissions", PermissionListView.as_view()),
    path("access/assign-role", AssignRoleView.as_view()),
    path("access/assign-permission", AssignPermissionView.as_view()),
]
