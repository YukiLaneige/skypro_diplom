# Дипломный проект: Автоматизация тестирования веб-приложения Habitica

Проект содержит набор UI и API автотестов для проверки ключевого функционала трекера привычек [Habitica](https://habitica.com).

## Стек технологий
* Язык: Python 3.11+
* Фреймворк тестирования: pytest
* UI-автоматизация: Selenium WebDriver (паттерн Page Object)
* API-автоматизация: Requests
* Отчетность: Allure Report

## Структура проекта
* api/habitica_api.py — методы для работы с REST API v3 Habitica.
* pages/ — классы страниц (BasePage, LoginPage, TasksPage).
* tests/test_api.py — 5 API-автотестов (позитивные и негативные проверки).
* tests/test_ui.py — 5 UI-автотестов (авторизация, создание, редактирование, выполнение и удаление задач).
* conftest.py — фикстуры инициализации WebDriver, API-клиента и очистки тестовых данных.
* config.py — настройки окружения (URL, учетные данные, API-ключи).

## Подготовка и запуск

1. Клонируйте репозиторий и перейдите в папку проекта:
   ```bash
   git clone <ссылка_на_ваш_репозиторий>
   cd habitica-diploma-tests
   ```

2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

3. Заполните учетные данные в файле `config.py`:
   * `USER_ID` и `API_TOKEN` (из раздела Настройки -> API в профиле Habitica)
   * `EMAIL` и `PASSWORD` от тестового аккаунта

4. Запустите все тесты с сохранением результатов для Allure:
   ```bash
   pytest --alluredir=allure-results
   ```

5. Сформируйте и откройте отчет Allure:
   ```bash
   allure serve allure-results
   ```
