from solenne_pages.shop_page import ShopPage


class LoginPage(ShopPage):
    def __init__(self, page):
        super().__init__(page)

    __USER_NAME = "#_username"
    __PASSWORD = "#_password"
    __SIGNIN_BTN = "#login-button"
    __LOGIN_ERROR = ".auth-card .alert"

    def login(self, email, password):
        self.fill_text(self.__USER_NAME, email)
        self.fill_text(self.__PASSWORD, password)
        self.click(self.__SIGNIN_BTN)

    def get_login_error(self):
        return self.get_text(self.__LOGIN_ERROR)
