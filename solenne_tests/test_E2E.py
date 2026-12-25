from solenne_tests.base_test import BaseTest


class TestE2E(BaseTest):

    def test_e2e(self):

        self.login_page.login("shop@example.com", "sylius")
        self.cart_page.open_cart_page()
        self.cart_page.clear_cart()
        self.home_page.header.main_menu_link("Men")
        self.product_list_page.product_grid.select_first_product()
        self.product_page.add_to_cart()
        self.product_page.wait_for_page_ready()
        self.product_page.header.select_mini_cart()
        self.mini_cart.go_to_shopping_cart()
        self.cart_page.select_checkout()
        self.checkout_page.fill_shipping_info("Elad", "Tester", "New York", "10001", "123 Main Street", "United States",
                                              "New York", "+1 000 555 0000", "QA Automation Inc")
        self.checkout_page.radio_payment_method("Cash on delivery")
        self.checkout_page.select_pay_now()
        assert self.order_confirmation_page.is_order_placed(), "Order was not placed successfully"
