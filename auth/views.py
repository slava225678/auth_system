from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import LoginSerializer, RegisterSerializer
from .services import login_user


class RegisterView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {
                "message": "Пользователь создан",
                "user_id": user.id  # type: ignore
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token = login_user(
            serializer.validated_data["email"],  # type: ignore
            serializer.validated_data["password"],  # type: ignore
        )
        if not token:
            return Response(
                {"detail": "Неверные учетные данные"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        return Response({"access_token": token})


class LogoutView(APIView):

    def post(self, request):
        return Response({"message": "Выход из системы успешно выполнен"})
