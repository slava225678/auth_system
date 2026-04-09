from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from users.models import User

from .tokens import decode_token


class JWTAuthentication(BaseAuthentication):
    """
    Кастомный класс аутентификации, который извлекает JWT токен
    из заголовка Authorization, декодирует его и возвращает
    связанного пользователя. Ожидается, что токен передается в
    формате "Bearer <token>". Если токен отсутствует, неверного
    формата или недействителен, выбрасывается исключение AuthenticationFailed
    """

    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            raise AuthenticationFailed("Отсутствует заголовок авторизации")
        try:
            prefix, token = auth_header.split()
        except ValueError:
            raise AuthenticationFailed("Неверный формат заголовка авторизации")
        if prefix.lower() != "bearer":
            raise AuthenticationFailed("Неверный префикс токена")
        payload = decode_token(token)
        if not payload:
            raise AuthenticationFailed("Неверный или просроченный токен")
        user_id = payload.get("user_id")
        try:
            user = User.objects.get(id=user_id, is_active=True)
        except User.DoesNotExist:
            raise AuthenticationFailed("Пользователь не найден")
        return (user, None)

    def authenticate_header(self, request):
        return "Bearer"
