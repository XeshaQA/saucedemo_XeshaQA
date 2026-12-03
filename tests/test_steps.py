import allure
from models.models import UserCredentials, CheckoutData
from steps.checkout_steps import CheckoutSteps

USER = UserCredentials("standard_user", "secret_sauce")
CHECKOUT_DATA = CheckoutData(first_name="Тест", last_name="Тестович", postal_code="123")

@allure.feature("Step Layer")
class TestSteps:

    @allure.title("Позитивный сценарий оформления заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_checkout_via_steps(self, browser):
        steps = CheckoutSteps(browser)
        steps.login(USER) \
                .add_backpack() \
                .go_to_checkout()
        checkout_page = steps.fill_shipping_info(CHECKOUT_DATA)

        steps.finish_order(checkout_page)

        assert "Thank you for your order!" in checkout_page.get_complete_header()