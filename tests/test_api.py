import allure
import config
from api.habitica_api import HabiticaAPI


@allure.suite("API тесты Habitica")
class TestHabiticaAPI:

    @allure.title("API-1: Получение профиля пользователя")
    def test_get_user_profile(self, api: HabiticaAPI) -> None:
        response = api.get_user_profile()
        data = response.json()

        assert response.status_code == 200
        assert data["success"] is True
        assert data["data"]["id"] == config.USER_ID

    @allure.title("API-2: Создание новой задачи")
    def test_create_task(self, api: HabiticaAPI) -> None:
        task_name = "Купить молоко из API"
        response = api.create_task(task_name)
        data = response.json()

        assert response.status_code == 201
        assert data["success"] is True
        assert data["data"]["text"] == task_name

        api.delete_task(data["data"]["id"])

    @allure.title("API-3: Удаление существующей задачи")
    def test_delete_task(self, api: HabiticaAPI, temp_task_id: str) -> None:
        response = api.delete_task(temp_task_id)
        data = response.json()

        assert response.status_code == 200
        assert data["success"] is True

    @allure.title("API-4 (Негативный): Создание задачи без токена авторизации")
    def test_create_task_without_auth(self, api: HabiticaAPI) -> None:
        response = api.create_task("Задача без токена", authorized=False)
        data = response.json()

        assert response.status_code == 400
        assert data["success"] is False

    @allure.title("API-5 (Негативный): Создание задачи с пустым названием")
    def test_create_task_empty_text(self, api: HabiticaAPI) -> None:
        response = api.create_task("")
        data = response.json()

        assert response.status_code == 400
        assert data["success"] is False
