import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from models.models import UserCredentials

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message-container")

    @allure.step("Вход в систему")
    def login(self, user: UserCredentials):
        self.fill(self.USERNAME_INPUT, user.username)
        self.fill(self.PASSWORD_INPUT, user.password)
        self.click(self.LOGIN_BUTTON)
        return self

    @allure.step("Текст ошибки")
    def get_error(self):
        return self.get_text(self.ERROR_MESSAGE)