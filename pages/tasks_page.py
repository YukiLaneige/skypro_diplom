import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class TasksPage(BasePage):
    # Шапка профиля и поле быстрого добавления в колонке "Задачи"
    USER_HEADER = (By.CSS_SELECTOR, ".member-details")
    QUICK_ADD_TODO = (By.CSS_SELECTOR, ".todo textarea.quick-add")

    # Поля внутри модального окна редактирования задачи
    MODAL_TITLE_INPUT = (By.CSS_SELECTOR, ".modal-body input[type='text']")
    MODAL_SAVE_BUTTON = (By.CSS_SELECTOR, ".modal-footer button.btn-primary")
    MODAL_DELETE_BUTTON = (By.CSS_SELECTOR, ".delete-task-btn")

    def _task_locator_by_text(self, task_text: str) -> tuple:
        return (By.XPATH,
                f"//div[contains(@class, 'todo')]//p[contains(text(),"
                f" '{task_text}')]")

    def _checkbox_locator_by_text(self, task_text: str) -> tuple:
        return (
            By.XPATH,
            f"//p[contains(text(), "
            f"'{task_text}')]/ancestor::div[contains(@class,"
            f" 'task-content')]/preceding-sibling::div[contains(@class,"
            f" 'left-control')]",
        )

    @allure.step("Проверить, что отображается панель персонажа")
    def is_user_header_displayed(self) -> bool:
        return self.find_element(self.USER_HEADER).is_displayed()

    @allure.step("Создать задачу с названием '{task_text}'")
    def create_todo(self, task_text: str) -> None:
        field = self.find_element(self.QUICK_ADD_TODO)
        field.click()
        field.send_keys(task_text)
        field.send_keys(Keys.ENTER)

    @allure.step("Проверить, что задача '{task_text}' есть в списке")
    def is_task_visible(self, task_text: str) -> bool:
        return self.find_element(
            self._task_locator_by_text(task_text)).is_displayed()

    @allure.step("Изменить название задачи '{old_text}' на '{new_text}'")
    def edit_todo_title(self, old_text: str, new_text: str) -> None:
        self.click_element(self._task_locator_by_text(old_text))
        self.input_text(self.MODAL_TITLE_INPUT, new_text)
        self.click_element(self.MODAL_SAVE_BUTTON)

    @allure.step("Отметить задачу '{task_text}' выполненной")
    def complete_todo(self, task_text: str) -> None:
        self.click_element(self._checkbox_locator_by_text(task_text))

    @allure.step("Удалить задачу '{task_text}'")
    def delete_todo(self, task_text: str) -> None:
        self.click_element(self._task_locator_by_text(task_text))
        self.click_element(self.MODAL_DELETE_BUTTON)
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    @allure.step("Проверить, что задача '{task_text}' исчезла из списка")
    def is_task_disappeared(self, task_text: str) -> bool:
        return self.wait.until(
            EC.invisibility_of_element_located(
                self._task_locator_by_text(task_text))
        )
