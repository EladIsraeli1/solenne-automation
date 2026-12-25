from solenne_pages.cart_page import CartPage
from solenne_pages.checkout_page import CheckoutPage
from solenne_pages.components.mini_cart import MiniCart
from solenne_pages.login_page import LoginPage
from solenne_pages.product_page import ProductPage
from solenne_pages.account_page import AccountPage
from solenne_pages.admin_login_page import AdminLoginPage
from solenne_pages.brands_page import BrandsPage
from solenne_pages.home_page import HomePage
from solenne_pages.order_confirmation_page import OrderConfirmationPage
from solenne_pages.product_list_page import ProductListPage
from solenne_pages.register_confirmation_page import RegisterConfirmationPage
from solenne_pages.register_page import RegisterPage
from solenne_pages.search_results_page import SearchResultsPage
from solenne_pages.shop_page import ShopPage
from solenne_pages.wishlist_page import WishlistPage


class BaseTest:
    account_page: AccountPage
    admin_login_page: AdminLoginPage
    brands_page: BrandsPage
    cart_page: CartPage
    checkout_page: CheckoutPage
    home_page: HomePage
    login_page: LoginPage
    order_confirmation_page: OrderConfirmationPage
    product_list_page: ProductListPage
    product_page: ProductPage
    register_page: RegisterPage
    search_results_page: SearchResultsPage
    shop_page: ShopPage
    wishlist_page: WishlistPage
    mini_cart: MiniCart
    register_confirmation_page: RegisterConfirmationPage


