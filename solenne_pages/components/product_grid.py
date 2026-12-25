from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from solenne_pages.base_page import BasePage


class ProductGrid(BasePage):

    def __init__(self, page):
        super().__init__(page)

    __PRODUCT_NAMES = ".products-grid .product-card .link-reset div:nth-child(2)"
    __PRODUCT_BRANDS = ".products-grid .product-card .link-reset div:nth-child(1)"
    __PRODUCTS_AREA_LIST = ".products-grid .product-card"
    __SORT_BUTTON = "main .dropdown-toggle"
    __SORT_OPTIONS = "main a.dropdown-item[href*='order_by']"
    __PRODUCT_PRICES = ".products-grid .product-card .fw-bold"

    def get_results_count(self):
        return self.page.locator(self.__PRODUCTS_AREA_LIST).count()

    def are_all_results_from_brand(self, brand):
        brands = self.page.locator(self.__PRODUCT_BRANDS)
        try:
            brands.first.wait_for(state="visible", timeout=5000)
        except PlaywrightTimeoutError:
            print(f"No results found for brand '{brand}'")
            return False
        for i in range(brands.count()):
            card_brand = brands.nth(i).inner_text().strip()
            if card_brand.lower() != brand.lower():
                print(f"Result {i + 1} is from '{card_brand}', not '{brand}'")
                return False
        return True

    def is_word_in_first_results(self, word, amount=3):
        names = self.page.locator(self.__PRODUCT_NAMES)
        try:
            names.first.wait_for(state="visible", timeout=5000)
        except PlaywrightTimeoutError:
            print(f"No results found for '{word}'")
            return False
        count = min(amount, names.count())
        for i in range(count):
            name = names.nth(i).inner_text().strip()
            if word.lower() not in name.lower():
                print(f"Result {i + 1} does not contain '{word}': '{name}'")
                return False
        return True

    def select_first_product(self):
        self.page.locator(self.__PRODUCTS_AREA_LIST).first.click()
        self.page.wait_for_url("**/products/**")

    def get_first_product_name(self):
        return self.page.locator(self.__PRODUCT_NAMES).first.inner_text().strip()

    def select_product_name(self, product_name):
        products_list = self.page.locator(self.__PRODUCT_NAMES)
        products_list.first.wait_for(state="visible")
        for i in range(products_list.count()):
            title = products_list.nth(i).inner_text().strip()
            if title == product_name:
                products_list.nth(i).click()
                return
        raise ValueError(f"Product '{product_name}' not found")

    def select_sort(self, option):
        self.page.locator(self.__SORT_BUTTON).last.click()
        options = self.page.locator(self.__SORT_OPTIONS)
        for i in range(options.count()):
            if options.nth(i).inner_text().strip() == option:
                options.nth(i).click()
                self.page.wait_for_url("**order_by**")
                return
        print(f"Sort option '{option}' not found")

    def get_prices(self):
        prices_list = self.page.locator(self.__PRODUCT_PRICES)
        prices_list.first.wait_for()
        prices = []
        for i in range(prices_list.count()):
            text = prices_list.nth(i).inner_text().strip()
            prices.append(float(text.replace("$", "").replace(",", "")))
        return prices
