import allure
from selenium.webdriver.support.wait import WebDriverWait

from models.models import UserCredentials, CheckoutData
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

USER = UserCredentials("standard_user", "secret_sauce")
CHECKOUT_DATA = CheckoutData(first_name="Тест", last_name="Тестович", postal_code="123")

@allure.feature("Оформление заказа")
class TestCheckout:
    @allure.title("Позитивный сценарий")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_checkout(self, browser):
        LoginPage(browser).open().login(USER)
        InventoryPage(browser).add_backpack().open_cart()

        CartPage(browser).go_to_checkout()
        checkout = CheckoutPage(browser)
        checkout.wait_for_page_load()
        checkout.fill_checkout_info(CHECKOUT_DATA).finish_checkout()
        assert "Thank you for your order!" in checkout.get_complete_header()

    @allure.title("Валидация пустых полей")
    def test_checkout_empty_fields(self, browser):
        LoginPage(browser).open().login(USER)
        InventoryPage(browser).add_backpack().open_cart()
        CartPage(browser).go_to_checkout()

        checkout = CheckoutPage(browser)
        checkout.wait_for_page_load()
        checkout.click(checkout.CONTINUE_BTN)

        error_text = checkout.get_error_message()
        assert "First Name is required" in error_text
