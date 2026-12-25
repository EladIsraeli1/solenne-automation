from solenne_pages.shop_page import ShopPage


class CartPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __URL = "https://solenne.sylius.com/en_US/cart/"
    __CHECKOUT_BTN = "#live-1310533976-0  [type='submit']"
    __CLEAR_CART_BUTTON = "[data-live-action-param='clearCart']"
    __PRODUCT_NAME = ".cart-items-list .cart-item-title a"
    __PRODUCT_SIZE = ".cart-items-list .fs-6:has-text('Size') .fw-light"

    def open_cart_page(self):
        self.page.goto(self.__URL)

    def clear_cart(self):
        button = self.page.locator(self.__CLEAR_CART_BUTTON)
        if button.count() > 0:
            button.click()

    def select_checkout(self):
        self.click(self.__CHECKOUT_BTN)

    def get_product_name(self):
        return self.get_text(self.__PRODUCT_NAME)

    def get_product_size(self):
        return self.get_text(self.__PRODUCT_SIZE)
