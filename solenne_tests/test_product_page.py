from solenne_tests.base_test import BaseTest


class TestProductPage(BaseTest):

    def test_product_name_matches_list(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        expected_name = self.search_results_page.product_grid.get_first_product_name()
        self.search_results_page.product_grid.select_first_product()
        actual_name = self.product_page.get_product_title()
        assert actual_name == expected_name, f"Expected '{expected_name}', but got: '{actual_name}'"

    def test_product_price_matches_list(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        expected_price = self.search_results_page.product_grid.get_prices()[0]
        self.search_results_page.product_grid.select_first_product()
        actual_price = self.product_page.get_product_price()
        assert actual_price == expected_price, f"Expected '{expected_price}', but got: '{actual_price}'"

    def test_select_color_changes_name(self):
        self.page.goto("https://solenne.sylius.com/en_US/products/contemporary-a-line-dress")
        color_before = self.product_page.get_selected_color()
        assert color_before == "White", f"Expected 'White' before the change, but got: '{color_before}'"
        self.product_page.select_second_color()
        assert self.product_page.is_color_selected("Grey"), "Color name did not change to 'Grey'"

    def test_out_of_stock_letter_size_cannot_be_selected(self):
        self.page.goto("https://solenne.sylius.com/en_US/products/sophisticated-slim-fit-shirt")
        assert self.product_page.is_size_disabled("S", "size_letter"), "Size S is out of stock, but it can be selected"
        assert not self.product_page.is_size_disabled("L", "size_letter"), "Size L is in stock, but it is disabled"

