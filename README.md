# Система аутентификации управления доступом для пользователей

### Система реализована на DRF + Nginx + Postgres + JWT

## Схема

**Пользователь (User)**  
↓  
**Роль (Role)** — назначается пользователю через `UserRole`  
↓  
**Разрешения (Permission)** — привязываются к ролям через `RolePermission`

## Пример

- Пользователь Иван имеет роль `admin`.
- Роль `admin` содержит разрешения `view_users`, `edit_users`.
- При обращении к API `/roles/`, система:
    - проверяет JWT-токен (401 при отсутствии),
    - проверяет, есть ли у пользователя роль `admin` (403 при отсутствии),
    - выдает данные при наличии доступа.

## Коды ошибок

- **401 Unauthorized** — пользователь не вошёл в систему.
- **403 Forbidden** — пользователь вошёл, но не имеет нужных прав.

## Примеры возможного использования правил:

```
view_users — может запрашивать список/просматривать профили пользователей.

create_user — может создавать новых пользователей.

edit_user — может редактировать чужие профили.

delete_user — может деактивировать (soft-delete) пользователей.

view_resource — смотреть ресурс.

edit_resource — редактировать ресурс.

delete_resource — удалять ресурс.
```

## Инструкция по установке и запуску:

```
0. Создайте виртуальное окружение python -m venv venv
1. git clone https://github.com/ThreeToads/Auth_User_App
2. Создайте файл .env  по примеру example.env
3. Запустите docker-compose.yml: docker compose up --build
4. Создайте суперпользователя docker compose exec auth_app_backend python manage.py createsuperuser
5. Загрузите тестовые данные: docker compose exec auth_app_backend python manage.py loaddata auth_user/fixtures/initial_data.json
```

### Проверка работоспособности:

```
По маршрутам:
http://127.0.0.1:8000/swagger/
http://127.0.0.1:8000/admin/
```