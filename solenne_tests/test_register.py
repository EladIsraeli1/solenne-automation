import time

from solenne_tests.base_test import BaseTest


class TestRegister(BaseTest):

    def test_register(self):
        email = f"elad{int(time.time())}@test.com"
        self.register_page.register("Elad", "Israeli", email, "0520000000", "123456", "123456")
        assert self.register_confirmation_page.is_registration_successful(), \
            f"Registration failed for '{email}': 'Thank you for your registration' title was not displayed"

    def test_register_invalid_email(self):
        self.register_page.register("Elad", "Israeli", "elad@@gamil.com", "0520000000", "123456", "123456")
        error = self.register_page.get_email_error()
        assert error.strip() == "This email is invalid.", f"Expected 'This email is invalid.', but got: '{error}'"
        assert "/register" in self.page.url, f"Expected to stay on register page, but URL is: {self.page.url}"

    def test_register_unmatched_password(self):
        email = f"elad{int(time.time())}@test.com"
        self.register_page.register("Elad", "Israeli", email, "0520000000", "123456", "1234567")
        error = self.register_page.get_password_error()
        assert error.strip() == "The entered passwords don't match", \
            f"Expected 'The entered passwords don't match', but got: '{error}'"
        assert "/register" in self.page.url, f"Expected to stay on register page, but URL is: {self.page.url}"

