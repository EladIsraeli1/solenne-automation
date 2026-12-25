from solenne_pages.base_page import BasePage
from solenne_pages.components.footer import Footer


class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.footer = Footer(page)

    __FIRST_NAME = "#sylius_live_one_page_checkout_checkout_shippingAddress_firstName"
    __LAST_NAME = "#sylius_live_one_page_checkout_checkout_shippingAddress_lastName"
    __CITY = "#sylius_live_one_page_checkout_checkout_shippingAddress_city"
    __POSTCODE = "#sylius_live_one_page_checkout_checkout_shippingAddress_postcode"
    __STREET_ADDRESS = "#sylius_live_one_page_checkout_checkout_shippingAddress_street"
    __COUNTRY = "#sylius_live_one_page_checkout_checkout_shippingAddress_countryCode"
    __PROVINCE = "#sylius_live_one_page_checkout_checkout_shippingAddress_provinceName"
    __PHONE_NUMBER = "#sylius_live_one_page_checkout_checkout_shippingAddress_phoneNumber"
    __COMPANY = "#sylius_live_one_page_checkout_checkout_shippingAddress_company"
    __RADIO_PAYMENT = "[data-controller='payment-auto-select'] label"
    __PAY_NOW_BTN = "[form='checkout-form']"

    def fill_shipping_info(self, first_name, last_name, city, postcode, street_address, country, province=None,
                           phone_number=None, company=None):
        self.page.locator(self.__COUNTRY).select_option(label=country)
        self.fill_text(self.__FIRST_NAME, first_name)
        self.fill_text(self.__LAST_NAME, last_name)
        self.fill_text(self.__CITY, city)
        self.fill_text(self.__POSTCODE, postcode)
        self.fill_text(self.__STREET_ADDRESS, street_address)
        if province:
            self.fill_text(self.__PROVINCE, province)
        if phone_number:
            self.fill_text(self.__PHONE_NUMBER, phone_number)
        if company:
            self.fill_text(self.__COMPANY, company)

    def radio_payment_method(self, payment_method):
        payment_list = self.page.locator(self.__RADIO_PAYMENT)
        for i in range(payment_list.count()):
            title = payment_list.nth(i).inner_text().strip()
            if title == payment_method:
                payment_list.nth(i).check()
                return
        raise ValueError(f"Payment method '{payment_method}' not found")

    def select_pay_now(self):
        self.click(self.__PAY_NOW_BTN)
