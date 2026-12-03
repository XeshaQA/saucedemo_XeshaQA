import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class CartPage(BasePage):
    URL = "https://www.saucedemo.com/cart.html"

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BACKPACK_BTN = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT_BTN = (By.ID, "checkout")

    @allure.step("Загрузка страницы корзины")
    def wait_for_page_load(self):
        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(self.CHECKOUT_BTN)
        )
        return self

    @allure.step("Получить список товаров из корзины")
    def get_item_names(self):
        items = self.find_all(self.ITEM_NAMES)
        return [item.text for item in items]


    @allure.step("Удалить рюкзак из корзины")
    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK_BTN)
        return self


    @allure.step("Начать оформление заказа")
    def go_to_checkout(self):
        self.click(self.CHECKOUT_BTN)
        return self


    @allure.step("Получить количество товаров из корзины")
    def get_items_count(self):
        return len(self.find_all(self.CART_ITEMS))