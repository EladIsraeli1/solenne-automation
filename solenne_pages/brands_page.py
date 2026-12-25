from solenne_pages.shop_page import ShopPage


class BrandsPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __BRAND_LINKS = "main a[href*='/taxons/brands/']"

    def select_brand(self, brand):
        links = self.page.locator(self.__BRAND_LINKS)
        links.first.wait_for(state="visible")
        for i in range(links.count()):
            if links.nth(i).inner_text().strip() == brand:
                links.nth(i).click()
                self.page.wait_for_url("**/taxons/brands/**")
                return
        raise ValueError(f"Brand '{brand}' not found")
