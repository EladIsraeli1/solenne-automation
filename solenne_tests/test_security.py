from solenne_tests.base_test import BaseTest


class TestSecurity(BaseTest):

    #   כניסה ישירה לדף ההזמנות מבלי להתחבר לאתר
    def test_orders_security(self):
        self.page.goto("https://solenne.sylius.com/en_US/account/orders")
        assert "/login" in self.page.url, f"Private page opened without login! URL: {self.page.url}"
        assert "/account" not in self.page.url, f"User stayed on account page: {self.page.url}"

    # הודעת השגיאה בהתחברות לא מגלה אם האימייל רשום באתר
    def test_login_error_does_not_reveal_registered_email(self):
        self.login_page.login("shop@example.com", "wrong12345")
        wrong_password_error = self.login_page.get_login_error()

        self.page.goto("https://solenne.sylius.com/en_US/login")
        self.login_page.login("notregistered987@example.com", "wrong12345")
        wrong_email_error = self.login_page.get_login_error()

        assert wrong_password_error == wrong_email_error, \
            f"Different errors: '{wrong_password_error}' / '{wrong_email_error}'"

    # כניסה לאזור האישי לאחר התנתקות מהאתר
    def test_account_is_blocked_after_logout(self):
        self.login_page.login("shop@example.com", "sylius")
        assert self.home_page.header.is_logged_in(), "Login failed"
        self.home_page.header.logout()
        self.page.goto("https://solenne.sylius.com/en_US/account/orders")
        assert "/login" in self.page.url, f"Account is open after logout, URL is: {self.page.url}"

    # כניסה בכתובת לא מאובטחת מעבירה לכתובת מאובטחת
    def test_http_redirects_to_https(self):
        self.page.goto("http://solenne.sylius.com/en_US/")
        assert self.page.url.startswith("https://"), f"Site is not secured, URL is: {self.page.url}"
