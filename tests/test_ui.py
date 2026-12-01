import allure
from selenium.webdriver.remote.webdriver import WebDriver
from api.habitica_api import HabiticaAPI
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage


@allure.suite("UI тесты Habitica")
class TestHabiticaUI:

    @allure.title("ТК-1: Успешная авторизация пользователя")
    def test_successful_login(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        login_page.login()

        assert tasks_page.is_user_header_displayed() is True

    @allure.title("ТК-2: Создание новой задачи в колонке Задачи")
    def test_create_todo_task(self,
                              driver: WebDriver, api: HabiticaAPI) -> None:
        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)
        task_name = "UI тест: Купить молоко"

        login_page.login()
        tasks_page.create_todo(task_name)

        assert tasks_page.is_task_visible(task_name) is True

        tasks_page.delete_todo(task_name)

    @allure.title("ТК-3: Редактирование названия существующей задачи")
    def test_edit_todo_task(self, driver: WebDriver, api: HabiticaAPI) -> None:
        old_name = "UI тест: Старое название"
        new_name = "UI тест: Новое название"
        task_id = api.create_task(old_name).json()["data"]["id"]

        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        login_page.login()
        tasks_page.edit_todo_title(old_name, new_name)

        assert tasks_page.is_task_visible(new_name) is True

        api.delete_task(task_id)

    @allure.title("ТК-4: Выполнение задачи (отметка чекбокса)")
    def test_complete_todo_task(self, driver: WebDriver,
                                api: HabiticaAPI) -> None:
        task_name = "UI тест: Задача для выполнения"
        task_id = api.create_task(task_name).json()["data"]["id"]

        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        login_page.login()
        tasks_page.complete_todo(task_name)

        assert tasks_page.is_task_disappeared(task_name) is True

        api.delete_task(task_id)

    @allure.title("ТК-5: Удаление задачи через интерфейс")
    def test_delete_todo_task(self, driver: WebDriver,
                              api: HabiticaAPI) -> None:
        task_name = "UI тест: Задача для удаления"
        api.create_task(task_name)

        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        login_page.login()
        tasks_page.delete_todo(task_name)

        assert tasks_page.is_task_disappeared(task_name) is True
