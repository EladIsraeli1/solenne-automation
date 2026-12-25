from solenne_pages.base_page import BasePage


class RegisterPage(BasePage):
    def __init__(self, page):
        super().__init__(page)


    __CREATE_ACCOUNT_BTN = ".auth-card a[href*='register']"
    __FIRST_NAME = "#sylius_shop_customer_registration_firstName"
    __LAST_NAME = "#sylius_shop_customer_registration_lastName"
    __EMAIL = "#sylius_shop_customer_registration_email"
    __PHONE_NUMBER = "#sylius_shop_customer_registration_phoneNumber"
    __PASSWORD = "#sylius_shop_customer_registration_user_plainPassword_first"
    __CONFIRM_PASSWORD = "#sylius_shop_customer_registration_user_plainPassword_second"
    __REGISTER_BTN = "#register-button"
    __EMAIL_ERROR_MSG = "#sylius_shop_customer_registration_email + .invalid-feedback"
    __PASSWORD_ERROR_MSG="[data-controller='password-visibility'] .invalid-feedback"


    def register(self, first_name, last_name, email, phone_number, password, confirm_password):
        self.click(self.__CREATE_ACCOUNT_BTN)
        self.fill_text(self.__FIRST_NAME, first_name)
        self.fill_text(self.__LAST_NAME, last_name)
        self.fill_text(self.__EMAIL, email)
        self.fill_text(self.__PHONE_NUMBER, phone_number)
        self.fill_text(self.__PASSWORD, password)
        self.fill_text(self.__CONFIRM_PASSWORD, confirm_password)
        self.click(self.__REGISTER_BTN)


    def get_email_error(self):
        return self.get_text(self.__EMAIL_ERROR_MSG)

    def get_password_error(self):
        return self.get_text(self.__PASSWORD_ERROR_MSG)





