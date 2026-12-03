import allure
import pytest
from models.models import UserCredentials
from pages.login_page import LoginPage

VALID_USER = UserCredentials("standard_user", "secret_sauce")
LOCKED_USER = UserCredentials("locked_out_user", "secret_sauce")
INVALID_USER = UserCredentials("invalid_user", "secret_sauce")
EMPTY_PASSWORD = UserCredentials("empty_password", "")
EMPTY_USERNAME = UserCredentials("", "secret_sauce")
@allure.feature("Авторизация")
@allure.story("Вход в систему")
class TestLogin:

    @allure.title("Успешный вход, данные корректные")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self, browser):
        login_page = LoginPage(browser)

        login_page.open().login(VALID_USER)
        assert "inventory.html" in browser.current_url

    @allure.title("Вход с заблокированным пользователем")
    def test_login_locked_user(self, browser):
        login_page = LoginPage(browser)
        login_page.open().login(LOCKED_USER)

        error_text = login_page.get_error()
        assert "Epic sadface: Sorry, this user has been locked out." in error_text

    @allure.title('Вход с неправильным паролем')
    @pytest.mark.parametrize("user", [INVALID_USER])
    def test_login_invalid_user(self, browser, user):
        login_page = LoginPage(browser)
        login_page.open().login(user)

        error_text = login_page.get_error()
        assert "Epic sadface: Username and password do not match any user in this service" in error_text

    @allure.title('Вход с пустым паролем')
    @pytest.mark.parametrize("user", [EMPTY_PASSWORD])
    def test_login_empty_password(self, browser, user):
        login_page = LoginPage(browser)
        login_page.open().login(user)

        error_text = login_page.get_error()
        assert "Epic sadface: Password is required" in error_text

    @allure.title("Вход с пустым логином")
    @pytest.mark.parametrize("user", [EMPTY_USERNAME])
    def test_login_empty_username(self, browser, user):
        login_page = LoginPage(browser)
        login_page.open().login(user)

        error_text = login_page.get_error()
        assert "Epic sadface: Username is required" in error_text
