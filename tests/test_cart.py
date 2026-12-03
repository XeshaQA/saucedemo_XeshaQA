import allure
from models.models import UserCredentials
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

USER = UserCredentials("standard_user", "secret_sauce")

@allure.feature("Корзина")
class TestCart:

    @allure.title("Проверка добавления товара в корзину")
    def test_add_item(self, browser):
        LoginPage(browser).open().login(USER)
        InventoryPage(browser).add_backpack().open_cart()

        cart = CartPage(browser)
        cart.wait_for_page_load()

        item_names = cart.get_item_names()

        assert "Sauce Labs Backpack" in item_names
        assert cart.get_items_count() == 1

