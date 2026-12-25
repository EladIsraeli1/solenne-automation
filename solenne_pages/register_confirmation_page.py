from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from solenne_pages.shop_page import ShopPage


class RegisterConfirmationPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __REGISTRATION_CONFIRMATION_MSG = "[data-route='sylius_shop_register_thank_you'] h1"

    def registration_confirmation_msg(self):
        return self.get_text(self.__REGISTRATION_CONFIRMATION_MSG)

    def is_registration_successful(self):
        try:
            self.page.locator(self.__REGISTRATION_CONFIRMATION_MSG).wait_for(timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False
