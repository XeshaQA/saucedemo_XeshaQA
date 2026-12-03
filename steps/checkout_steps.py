import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from models.models import UserCredentials, CheckoutData

class CheckoutSteps:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Шаг 1: Авторизация")
    def login(self, user: UserCredentials):
        LoginPage(self.driver).open().login(user)
        return self

    @allure.step("Шаг 2: Добавление товара в корзину")
    def add_backpack(self):
        InventoryPage(self.driver).add_backpack()
        return self

    @allure.step("Шаг 3: Оформление заказа")
    def go_to_checkout(self):
        InventoryPage(self.driver).open_cart()
        CartPage(self.driver).go_to_checkout()
        return self

    @allure.step("Шаг 4: Заполнение данных")
    def fill_shipping_info(self, data: CheckoutData):
        checkout = CheckoutPage(self.driver)
        checkout.wait_for_page_load()
        checkout.fill_checkout_info(data)
        return checkout

    @allure.step("Шаг 5: Результат оформления заказа")
    def finish_order(self, checkout_page: CheckoutPage):
        checkout_page.finish_checkout()
        return checkout_page