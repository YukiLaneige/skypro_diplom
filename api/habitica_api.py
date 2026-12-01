import allure
import requests
import config


class HabiticaAPI:
    def __init__(self) -> None:
        self.base_url = config.BASE_URL
        self.headers = {
            "x-api-user": config.USER_ID,
            "x-api-key": config.API_TOKEN,
            "x-client": f"{config.USER_ID}-MyApiTests",
            "Content-Type": "application/json",
        }

    @allure.step("Получить данные профиля пользователя")
    def get_user_profile(self) -> requests.Response:
        return requests.get(f"{self.base_url}/api/v3/user",
                            headers=self.headers)

    @allure.step("Создать новую задачу: {text}")
    def create_task(self, text: str,
                    authorized: bool = True) -> requests.Response:
        body = {
            "text": text,
            "type": "todo",
        }
        headers = self.headers if authorized else \
            {"Content-Type": "application/json"}
        return requests.post(
            f"{self.base_url}/api/v3/tasks/user",
            json=body,
            headers=headers,
        )

    @allure.step("Удалить задачу по ID: {task_id}")
    def delete_task(self, task_id: str) -> requests.Response:
        return requests.delete(
            f"{self.base_url}/api/v3/tasks/{task_id}",
            headers=self.headers,
        )
