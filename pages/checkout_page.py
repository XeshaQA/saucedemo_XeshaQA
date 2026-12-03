import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from models.models import CheckoutData

class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message-container")

    FINISH_BTN = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self):
        WebDriverWait(self.driver, self.timeout).until(EC.visibility_of_element_located(self.FIRST_NAME))
        return self

    @allure.step("Заполнение данных для доставки")
    def fill_checkout_info(self, data: CheckoutData):
        self.fill(self.FIRST_NAME, data.first_name)
        self.fill(self.LAST_NAME, data.last_name)
        self.fill(self.POSTAL_CODE, data.postal_code)
        self.click(self.CONTINUE_BTN)
        return self

    @allure.step("Завершение оформления заказа")
    def finish_checkout(self):
        self.click(self.FINISH_BTN)
        return self

    @allure.step("Результат успешного заказа")
    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Текст ошибки")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)