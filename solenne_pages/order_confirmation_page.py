from solenne_pages.shop_page import ShopPage


class OrderConfirmationPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __ORDER_MESSAGE = "[data-test-thank-you] + p"
    __ORDER_NUMBER = "[data-test-thank-you] + p strong"

    def is_order_placed(self):
        message = self.get_text(self.__ORDER_MESSAGE)
        if "placed successfully" in message:
            return True
        else:
            return False

    def get_order_number(self):
        order_number = self.get_text(self.__ORDER_NUMBER)
        return order_number
