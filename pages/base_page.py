from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")
    URL = None

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout

    def open(self, url=None):
        target_url = url or self.URL
        if target_url is None:
            raise ValueError("Не задан URL страницы")
        self.driver.get(target_url)
        return self

    def find(self,locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return self

    def fill(self, locator, value):
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)
        return self

    def get_text(self, locator):
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

        return element.text

    def open_cart(self):
        return self.click(self.CART_BUTTON)
