# Sprint_5 - Финальный проект UI-автотесты для сервиса "Доска"
## Описание

Проект содержит UI-автотесты на Selenium для учебного сервиса "Доска" https://qa-desk.education-services.ru/

## Структура

- `conftest.py` - Фикстура `driver` (Chrome, maximize_window, quit после теста)
- `locators.py` - Локаторы и константа `BASE_URL`
- `tests/` - 7 тестовых модулей:
  - `test_registration.py` - Регистрация пользователя
  - `test_registration_invalid_email.py` - Регистрация пользователя c email не по маске
  - `test_registration_existing_user.py` - Регистрация уже существующего пользователя
  - `test_login.py` - Login пользователя
  - `test_logout.py` - Logout пользователя
  - `test_advertisement_unauthorized.py` - Создание объявления неавторизованным пользователем
  - `test_advertisement_authorized.py` - Создание объявления авторизованным пользователем

## Запуск

```bash
pytest tests/