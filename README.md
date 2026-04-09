# Custom Authentication and Authorization System (RBAC)

## Описание проекта

Данное приложение представляет собой backend-сервис, реализующий **собственную систему аутентификации и авторизации пользователей** с использованием принципов **RBAC (Role-Based Access Control)**.

Основная задача проекта — реализовать механизм разграничения доступа пользователей к различным ресурсам системы без использования полностью готовых решений, предоставляемых фреймворком «из коробки».

В системе реализованы:

* регистрация пользователей
* аутентификация (login / logout)
* управление профилем пользователя
* мягкое удаление аккаунта
* система ролей и разрешений
* API для управления ролями и разрешениями
* демонстрационные mock-ресурсы для проверки системы доступа

Проект реализован на основе Django и Django REST Framework.

---

# Архитектура системы доступа

В системе реализована модель **RBAC (Role-Based Access Control)**.

Основные сущности:

**User**

Пользователь системы.

**Role**

Роль пользователя (например: admin, user).

**Permission**

Разрешение, определяющее доступ к определенному ресурсу и действию.

Структура разрешения:

```
resource + action
```

Пример:

```
users:read
users:update
mock_reports:read
```

**UserRole**

Связь между пользователем и ролью.

```
User -> Role
```

**RolePermission**

Связь между ролью и разрешением.

```
Role -> Permission
```

Таким образом доступ определяется следующим образом:

```
User → Role → Permission → Resource + Action
```

При обращении к ресурсу:

1. Система определяет пользователя.
2. Получает его роли.
3. Получает permissions для этих ролей.
4. Проверяет доступ к запрашиваемому ресурсу.

Если пользователь:

* не аутентифицирован → возвращается **401 Unauthorized**
* аутентифицирован, но не имеет доступа → возвращается **403 Forbidden**

---

# Технологический стек

* Python 3.12
* Django
* Django REST Framework
* PostgreSQL
* Docker
* Docker Compose

---

# Клонирование проекта

```bash
git clone https://github.com/slava225678/auth_system.git
cd auth_system
```

---

# Создание виртуального окружения

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python3.XX -m venv venv
source venv\Scripts\activate
```

---

# Установка зависимостей

```bash
pip install -r requirements.txt
```

---

# Переменные окружения

Создать файл `.env` в корне проекта.

Пример:

```
POSTGRES_DB=auth_system
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=db
POSTGRES_PORT=5432

DJANGO_SECRET_KEY=django-secret-key
```

---

# Запуск проекта через Docker

Сборка и запуск контейнеров:

```bash
docker compose up --build
```

Будут подняты контейнеры:

```
backend
db (PostgreSQL)
```

---

# Применение миграций

После запуска контейнеров выполнить:

```bash
docker compose exec backend python manage.py migrate
```

---

# Создание администратора

```bash
docker compose exec backend python manage.py createsuperuser
```

---

# Загрузка тестовых данных (fixtures)

В проекте присутствуют фикстуры для первоначального заполнения системы ролями и разрешениями.

Загрузка фикстур, выполните команду из корня проекта:

```bash
docker compose exec backend python manage.py loaddata initial_data
```

После загрузки будут созданы:

Роли:

```
admin
user
```

Разрешения:

```
users:read
users:update
users:delete
mock_reports:read
mock_orders:read
```

---

# Запуск сервера

Если используется Docker:

```
http://localhost:8000
```

---

# Основные API эндпоинты

## Регистрация пользователя

POST

```
/api/auth/register
```

Пример запроса:

```json
{
  "email": "ivan@example.com",
  "password": "test12345",
  "password_repeat": "test12345",
  "first_name": "Ivan",
  "last_name": "Ivanov"
}
```

Пример ответа:

```json
{
    "message": "Пользователь создан",
    "user_id": 1
}
```

---

# Login

POST

```
/api/auth/login
```

Запрос:

```json
{
  "email": "ivan@example.com",
  "password": "test12345"
}
```

Ответ:

```json
{
  "access_token": "Bearer Token пользователя"
}
```

После login пользователь считается аутентифицированным.

---

# Logout

POST

```
/api/auth/logout
```

Ответ:

```json
{
    "message": "Выход из системы успешно выполнен"
}
```

---

# Обновление профиля

PATCH

```
/api/auth/profile
```

Пример запроса:

```json
{
  "first_name": "Ivan Updated"
}
```

---

# Административная панель

Django admin доступна по адресу:

```
/admin
```

Через неё можно:

* управлять пользователями
* управлять ролями
* назначать роли
* управлять разрешениями

---
# Чтобы админу задать все права, нужно создать связь `admin -> superuser`
```
/admin/access_control/userrole/add/
```
После чего, уже можно разграничивать права остальным пользователям

---
# Удаление пользователя

DELETE

```
/api/users/me
```

Поведение:

* пользователь разлогинивается
* поле `is_active` устанавливается в `False`
* повторный login становится невозможным

---

# Управление ролями

Получение списка ролей:

```
GET /api/access/roles
```

Создание роли:

```
POST /api/access/roles
```

---

# Управление разрешениями

Получение списка permissions:

```
GET /api/access/permissions
```

Создание permission:

```
POST /api/access/permissions
```

---

# Назначение роли пользователю

```
POST /api/access/assign-role
```

Пример запроса:

```json
{
  "user_id": 1,
  "role_id": 1
}
```

---

# Назначение разрешения роли

```
POST /api/access/assign-permission
```

Пример:

```json
{
  "role_id": 1,
  "permission_id": 3
}
```

---

# Демонстрационные ресурсы (Mock)

Для демонстрации системы доступа реализованы mock-эндпоинты.

Получение списка отчетов:

```
GET /api/mock/reports
```

Получение списка заказов:

```
GET /api/mock/orders
```

Доступ к данным ресурсам зависит от разрешений пользователя.

Пример поведения:

Пользователь без аутентификации:

```
401 Unauthorized
```

Пользователь без разрешения:

```
403 Forbidden
```

Пользователь с разрешением:

```
200 OK
```

Ответ:

```json
[
  {
    "id": 1,
    "title": "Sales report"
  }
]
```

---

# Структура проекта

```
auth_system
│
├── access_control
│   ├── fixtures
│   │   └── initial_data.json - фикстуры
│   ├── admin.py
│   ├── models.py
│   ├── permissions.py
│   ├── serializers.py
│   ├── services.py
│   └── views.py
│
├── api
│   ├── apps.py
│   └── urls.py
│
├── auth
│   ├── serializers.py
│   ├── authentication.py
│   ├── services.py
│   ├── tokens.py
│   ├── models.py
│   └── views.py
│
├── config
│   ├── asgi.py
│   ├── settings.py - настройки проекта
│   ├── urls.py     - главный роутер
│   └── wsgi.py
│
├── mock_resources
│   ├── apps.py
│   └── views.py
│
├── users
│   ├── admin.py
│   ├── managers.py
│   ├── models.py
│   ├── serializers.py
│   └── views.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── manage.py
├── .env
└── README.md
```

---

# Основная цель проекта

Продемонстрировать реализацию:

* собственной системы аутентификации
* системы авторизации на основе ролей
* механизма разграничения доступа к ресурсам

без полной зависимости от встроенных механизмов фреймворка.
