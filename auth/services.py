from users.models import User

from .tokens import generate_token


def register_user(
        email,
        password,
        first_name,
        last_name, middle_name=""
):
    """
    Функция для регистрации нового пользователя.
    Создает объект User
    """
    user = User.objects.create(
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name,
        middle_name=middle_name,
    )
    user.set_password(password)
    user.save()

    return user


def login_user(
        email, password
):
    """
    Функция для входа пользователя.
    Проверяет email и пароль,
    возвращает токен при успешной аутентификации.
    """
    try:
        user = User.objects.get(email=email, is_active=True)
    except User.DoesNotExist:
        return None
    if not user.check_password(password):
        return None
    token = generate_token(user.pk)

    return token
