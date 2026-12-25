from solenne_tests.base_test import BaseTest


class TestSorting(BaseTest):

    def test_sort_cheapest(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        self.search_results_page.product_grid.select_sort("Cheapest")
        prices = self.search_results_page.product_grid.get_prices()
        for i in range(len(prices) - 1):
            assert prices[i] <= prices[i + 1], \
                f"Price {prices[i]} is before {prices[i + 1]}, not sorted from cheapest: {prices}"


    def test_sort_most_expensive(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        self.search_results_page.product_grid.select_sort("Most expensive")
        prices = self.search_results_page.product_grid.get_prices()
        for i in range(len(prices) - 1):
            assert prices[i] >= prices[i + 1], \
                f"Price {prices[i]} is before {prices[i + 1]}, not sorted from most expensive: {prices}"