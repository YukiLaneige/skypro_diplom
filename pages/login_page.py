import allure
from selenium.webdriver.common.by import By
import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "usernameInput")
    PASSWORD_INPUT = (By.ID, "passwordInput")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    @allure.step("Открыть страницу входа и авторизоваться")
    def login(self, email: str = config.EMAIL,
              password: str = config.PASSWORD) -> None:
        self.open(f"{config.BASE_URL}/login")
        self.input_text(self.USERNAME_INPUT, email)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)
