from rest_framework.response import Response
from rest_framework.views import APIView

from access_control.permissions import (ReadMockOrdersPermission,
                                        ReadMockReportsPermission)


class MockReportsView(APIView):
    """
    Возвращает список отчетов.
    """
    permission_classes = [ReadMockReportsPermission]

    def get(self, request):
        data = [
            {"id": 1, "name": "report 1"},
            {"id": 2, "name": "report 2"},
        ]
        return Response(data)


class MockOrdersView(APIView):
    """
    Возвращает список заказов.
    """
    permission_classes = [ReadMockOrdersPermission]

    def get(self, request):
        data = [
            {"id": 1, "name": "order 1"},
            {"id": 2, "name": "order 2"},
        ]
        return Response(data)
