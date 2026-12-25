import pytest
from solenne_pages.account_page import AccountPage
from solenne_pages.admin_login_page import AdminLoginPage
from solenne_pages.brands_page import BrandsPage
from solenne_pages.checkout_page import CheckoutPage
from solenne_pages.home_page import HomePage
from solenne_pages.login_page import LoginPage
from solenne_pages.order_confirmation_page import OrderConfirmationPage
from solenne_pages.product_list_page import ProductListPage
from solenne_pages.register_confirmation_page import RegisterConfirmationPage
from solenne_pages.register_page import RegisterPage
from solenne_pages.search_results_page import SearchResultsPage
from solenne_pages.shop_page import ShopPage
from solenne_pages.wishlist_page import WishlistPage
from solenne_pages.cart_page import CartPage
from solenne_pages.product_page import ProductPage


@pytest.fixture(scope="function", autouse=True)
def setup_page_class(request, browser):
    request.cls.page = browser.new_page()
    request.cls.page.goto("https://solenne.sylius.com/en_US/login")
    request.cls.account_page=AccountPage(request.cls.page)
    request.cls.admin_login_page= AdminLoginPage(request.cls.page)
    request.cls.brands_page= BrandsPage(request.cls.page)
    request.cls.cart_page= CartPage(request.cls.page)
    request.cls.checkout_page= CheckoutPage(request.cls.page)
    request.cls.home_page= HomePage(request.cls.page)
    request.cls.login_page= LoginPage(request.cls.page)
    request.cls.order_confirmation_page= OrderConfirmationPage(request.cls.page)
    request.cls.product_list_page= ProductListPage(request.cls.page)
    request.cls.product_page= ProductPage(request.cls.page)
    request.cls.register_page= RegisterPage(request.cls.page)
    request.cls.search_results_page= SearchResultsPage(request.cls.page)
    request.cls.shop_page= ShopPage(request.cls.page)
    request.cls.wishlist_page= WishlistPage(request.cls.page)
    request.cls.register_confirmation_page= RegisterConfirmationPage(request.cls.page)
    yield
    request.cls.page.close()





