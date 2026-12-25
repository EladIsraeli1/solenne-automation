from solenne_tests.base_test import BaseTest


class TestNavigation(BaseTest):

    # לחיצה על כפתור הלוגו מחזירה אל דף הבית
    def test_logo_returns_to_home_page(self):
        self.page.goto("https://solenne.sylius.com/en_US/taxons/men")
        self.product_list_page.header.click_logo()
        assert self.page.url == "https://solenne.sylius.com/en_US/", \
            f"Expected home page, but URL is: {self.page.url}"

        # בדיקת ניווט לקטגוריה נכונה
    def test_main_category_navigation(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.main_menu_link("Offers")
        assert self.product_list_page.is_category_title("Offers"), "Category title is not 'Offers'"

    # בדיקת ניווט לתת קטגוריות נכונות בmega-menu
    def test_mega_menu_navigation(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.select_from_mega_menu("Men", "Sneakers")
        assert self.product_list_page.is_category_title("Sneakers"), "Category title is not 'Sneakers'"

    # בדיקת מוצרים לפי מותג, דרך קטגוריה -מותגים
    def test_brands_navigation(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.main_menu_link("Brands")
        self.brands_page.select_brand("Nuvola")
        assert self.product_list_page.is_category_title("Nuvola"), "Page title is not 'Nuvola'"
        assert self.product_list_page.product_grid.are_all_results_from_brand(
            "Nuvola"), "Not all products are from 'Nuvola'"
        print("Test passed: all products on the Nuvola page are from Nuvola")
