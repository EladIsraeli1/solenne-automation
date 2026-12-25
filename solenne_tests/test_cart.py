from solenne_tests.base_test import BaseTest


class TestCart(BaseTest):

        # המוצר שהוספתי מופיע בעגלה
    def test_add_product_to_cart(self):
        self.page.goto("https://solenne.sylius.com/en_US/products/elegant-shift-dress")
        product_name = self.product_page.get_product_title()
        self.product_page.add_to_cart()
        self.page.goto("https://solenne.sylius.com/en_US/cart/")
        cart_name = self.cart_page.get_product_name()
        assert product_name.lower() in cart_name.lower(), f"Expected {product_name}, but cart shows: {cart_name}"

    # המידה שבחרתי היא המידה שמופיעה בעגלה
    def test_selected_size_in_cart(self):
        self.page.goto("https://solenne.sylius.com/en_US/products/elegant-shift-dress")
        self.product_page.select_size("38")
        self.product_page.add_to_cart()
        self.page.goto("https://solenne.sylius.com/en_US/cart/")
        cart_size = self.cart_page.get_product_size()
        assert "38" in cart_size, f"Expected size 38, but cart shows: {cart_size}"


    #הגדלת כמות בעגלה









