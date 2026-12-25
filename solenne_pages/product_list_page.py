from solenne_pages.components.product_grid import ProductGrid
from solenne_pages.shop_page import ShopPage


class ProductListPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)
        self.product_grid = ProductGrid(page)

    __CATEGORY_TITLE = "main h1"

    def is_category_title(self, expected_title):
        title = self.get_text(self.__CATEGORY_TITLE)
        return title.strip() == expected_title
