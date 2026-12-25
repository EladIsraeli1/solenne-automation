from solenne_pages.base_page import BasePage
from solenne_pages.components.footer import Footer
from solenne_pages.components.header import Header
from solenne_pages.components.mini_cart import MiniCart


class ShopPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.header = Header(page)
        self.footer = Footer(page)
        self.mini_cart = MiniCart(page)




