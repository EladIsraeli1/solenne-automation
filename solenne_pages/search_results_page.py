from solenne_pages.components.product_grid import ProductGrid
from solenne_pages.shop_page import ShopPage
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class SearchResultsPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)
        self.product_grid = ProductGrid(page)

    __NO_PRODUCTS_MESSAGE = "#bitbag_elasticsearch_search .text-center > .fs-5"
    __FILTER_BUTTONS = "#bitbag_elasticsearch_search .dropdown [data-bs-toggle='dropdown']"
    __BRAND_OPTIONS = ".dropdown-menu--brands a.dropdown-item"
    __FILTER_PANEL_BUTTON = "[data-bs-target='#offcanvasSearchFilters']"
    __FILTER_PANEL = "#offcanvasSearchFilters"
    __SIZE_OPTIONS = ".dropdown-menu--sizes a"

    def is_no_results_message(self):
        message = self.page.locator(self.__NO_PRODUCTS_MESSAGE)
        try:
            message.wait_for(state="visible", timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False

    # פותח את הפילטר השמאלי ביותר
    def open_filter_side_panel(self):
        self.click(self.__FILTER_PANEL_BUTTON)
        self.page.locator(self.__FILTER_PANEL).wait_for(state="visible")

    # פותח את שאר חמשת סוגי הפילטרים
    def open_filter_dropdown(self, filter_name):
        buttons = self.page.locator(self.__FILTER_BUTTONS)
        for i in range(buttons.count()):
            title = buttons.nth(i).locator("span").first.inner_text().strip()
            if title == filter_name:
                buttons.nth(i).click()
                return
        raise ValueError(f"Filter '{filter_name}' not found")

    def select_brand(self, brand):
        self.open_filter_dropdown("Brand")
        options = self.page.locator(self.__BRAND_OPTIONS)
        options.first.wait_for(state="visible")
        for i in range(options.count()):
            if options.nth(i).inner_text().strip() == brand:
                options.nth(i).click()
                self.page.wait_for_url("**brands**")
                return
        raise ValueError(f"Brand '{brand}' not found")

    # לבחור מתוך 3 סוגי מידות: (size_letter, size_number, shoe_size).
    def select_size(self, size, size_type="size_number"):
        self.open_filter_dropdown("Size")
        options = self.page.locator(self.__SIZE_OPTIONS)
        options.first.wait_for(state="visible")
        for i in range(options.count()):
            text = options.nth(i).inner_text().strip()
            link = options.nth(i).get_attribute("href") or ""
            if text.lower() == size.lower() and size_type in link:
                options.nth(i).click()
                self.page.wait_for_url("**size**")
                return
        raise ValueError(f"Size '{size}' ({size_type}) not found")
