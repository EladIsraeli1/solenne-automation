from solenne_pages.base_page import BasePage


class MiniCart(BasePage):
    def __init__(self, page):
        super().__init__(page)

    __SHOPPING_CART_BTN= "#offcanvasCart a[href$='/cart/']"


    def go_to_shopping_cart(self):
        self.click(self.__SHOPPING_CART_BTN)






