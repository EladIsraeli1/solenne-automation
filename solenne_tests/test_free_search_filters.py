import pytest
from solenne_tests.base_test import BaseTest


class TestFreeSearchFilters(BaseTest):

    # בדיקת סינון של חיפוש חופשי
    @pytest.mark.skip(reason="Blocked by Cloudflare bot protection on filter URLs")
    def test_brand_filter(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        self.search_results_page.select_brand("Nuvola")
        assert "brand-nuvola" in self.page.url, f"Brand filter is not in URL: {self.page.url}"
        assert self.search_results_page.product_grid.are_all_results_from_brand(
            "Nuvola"), "Not all results are from 'Nuvola'"

    # בדיקת שילוב של שני סינונים: מותג + מידה
    @pytest.mark.skip(reason="Blocked by Cloudflare bot protection on filter URLs")
    def test_brand_and_size_filters(self):
        self.page.goto("https://solenne.sylius.com/en_US/")
        self.home_page.header.search_through_bar("dress")
        self.search_results_page.select_brand("Nuvola")
        self.search_results_page.select_size("38")
        assert "brand-nuvola" in self.page.url, f"Brand filter is missing from URL: {self.page.url}"
        assert "size_number%5D%5B0%5D=38" in self.page.url, f"Size 38 filter is missing from URL: {self.page.url}"
        assert self.search_results_page.product_grid.are_all_results_from_brand(
            "Nuvola"), "Not all results are from 'Nuvola'"
