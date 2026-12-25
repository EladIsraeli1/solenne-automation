from solenne_tests.base_test import BaseTest


class TestFreeSearch(BaseTest):

    # בדיקת תוצאת חיפוש של מילה תקינה בשורת החיפוש
    def test_valid_free_search(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        assert self.search_results_page.product_grid.is_word_in_first_results(
            "dress"), "Not all first 3 results contain the word 'dress'"
        print("Test passed: first 3 results contain the word 'dress'")

        # בדיקה שלילית: חיפוש של מילה שלא קיימת באתר
    def test_invalid_free_search(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("AAAAAAA")
        assert self.search_results_page.is_no_results_message(), "'No products found' message is not displayed"
        assert self.search_results_page.product_grid.get_results_count() == 0, \
            f"Expected 0 results, but got: {self.search_results_page.product_grid.get_results_count()}"
        print("Test passed: no results for invalid keyword")
