import allure
from models.models import UserCredentials
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

USER = UserCredentials("standard_user", "secret_sauce")

@allure.feature("Страница с товарами")
class TestInventory:

    @allure.title("Добавление товара в корзину")
    def test_add_item(self, browser):
        LoginPage(browser).open().login(USER)
        inventory = InventoryPage(browser)
        inventory.add_backpack()

        assert inventory.get_cart_count() == "1"


    @allure.title("Удаление товара из корзины")
    def test_remove_item(self, browser):
      LoginPage(browser).open().login(USER)
      inventory = InventoryPage(browser)
      inventory.add_backpack().remove_backpack()
      assert inventory.get_cart_count() == 0

    @allure.title("Сортировка товаров по цене")
    def test_sort_by_price(self, browser):
      LoginPage(browser).open().login(USER)
      inventory = InventoryPage(browser)
      inventory.sort_by_price_low_to_high()
      prices = inventory.get_all_prices()
      assert prices == sorted(prices), f"Цены не отсортированы: {prices}"


