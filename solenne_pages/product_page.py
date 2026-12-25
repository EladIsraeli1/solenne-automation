from solenne_pages.shop_page import ShopPage
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class ProductPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __ADD_TO_CART_BTN = "form[name='sylius_shop_add_to_cart'] [type='submit']"
    __PRODUCT_TITLE = "main h1"
    __PRODUCT_PRICE = ".mb-2 .fs-4"
    __COLOR_OPTIONS = "[name='sylius_shop_add_to_cart'] label.d-block"
    __SELECTED_COLOR = "[data-color-selected-name]"
    __SUCCESS_MESSAGE = "[data-test-sylius-flash-message]"

    def add_to_cart(self):
        self.click(self.__ADD_TO_CART_BTN)
        self.page.locator(self.__SUCCESS_MESSAGE).first.wait_for()

    def get_product_title(self):
        return self.get_text(self.__PRODUCT_TITLE).strip()

    def get_product_price(self):
        text = self.page.locator(self.__PRODUCT_PRICE).first.inner_text().strip()
        return float(text.replace("$", "").replace(",", ""))

    def select_second_color(self):
        self.page.locator(self.__COLOR_OPTIONS).nth(1).click()

    def get_selected_color(self):
        return self.get_text(self.__SELECTED_COLOR).strip()

    def is_color_selected(self, color):
        try:
            self.page.locator(self.__SELECTED_COLOR, has_text=color).wait_for(timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False

    # לבחור מתוך 3 סוגי מידות: (size_letter, size_number, shoe_size).
    def select_size(self, size, size_type="size_number"):
        self.click(f"label:has(input[value='{size_type}_{size.lower()}'])")

    # לבחור מתוך 3 סוגי מידות: (size_letter, size_number, shoe_size).
    def is_size_disabled(self, size, size_type="size_number"):
        return self.page.locator(f"input[value='{size_type}_{size.lower()}']").is_disabled()


