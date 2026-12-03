import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_BIKE_LIGHT_BTN = (By.ID, "add-to-cart-sauce-labs-bike-light")
    REMOVE_BACKPACK_BTN = (By.ID, "remove-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")

    @allure.step("Добавление рюкзака в корзину")
    def add_backpack(self):
        self.click(self.ADD_BACKPACK_BTN)
        return self

    @allure.step("Добавление велосипедного фонаря в корзину")
    def add_bike_light(self):
        self.click(self.ADD_BIKE_LIGHT_BTN)
        return self

    @allure.step("Удаление рюкзака из корзины")
    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK_BTN)
        return self

    @allure.step("Количество товаров в корзине")
    def get_cart_count(self):
        badges = self.find_all(self.CART_BADGE)
        return badges[0].text if badges else 0

    @allure.step("Сортировка товаров по цене")
    def sort_by_price_low_to_high(self):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.find(self.SORT_DROPDOWN))
        dropdown.select_by_value('lohi')
        return self
    @allure.step("Получить список цен")
    def get_all_prices(self):
        price_elements = self.find_all(self.ITEM_PRICES)
        return [float(el.text.replace('$', '')) for el in price_elements]