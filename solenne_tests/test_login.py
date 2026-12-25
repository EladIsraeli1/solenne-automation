from solenne_tests.base_test import BaseTest


class TestLogin(BaseTest):

    def test_correct_credentials(self):
        self.login_page.login("shop@example.com", "sylius")
        assert "/en_US/" in self.page.url, f"Expected to redirect to home page: {self.page.url}"

    def test_wrong_password(self):
        self.login_page.login("shop@example.com", "12345")
        error = self.login_page.get_login_error()
        assert "Invalid credentials" in error, f"Expected 'Invalid credentials', but got: '{error}'"
        assert "/login" in self.page.url, f"Expected to stay on login page, but URL is: {self.page.url}"

    def test_wrong_email(self):
        self.login_page.login("shop1@example.com", "sylius")
        error = self.login_page.get_login_error()
        assert "Invalid credentials" in error, f"Expected 'Invalid credentials', but got: '{error}'"
        assert "/login" in self.page.url, f"Expected to stay on login page, but URL is: {self.page.url}"

    def test_blank_email(self):
        self.login_page.login("", "sylius")
        error = self.login_page.get_login_error()
        assert "Invalid credentials" in error, f"Expected 'Invalid credentials', but got: '{error}'"
        assert "/login" in self.page.url, f"Expected to stay on login page, but URL is: {self.page.url}"

    def test_blank_password(self):
        self.login_page.login("shop1@example.com", "")
        error = self.login_page.get_login_error()
        assert "Invalid credentials" in error, f"Expected 'Invalid credentials', but got: '{error}'"
        assert "/login" in self.page.url, f"Expected to stay on login page, but URL is: {self.page.url}"

    def test_blank_credentials(self):
        self.login_page.login("", "")
        error = self.login_page.get_login_error()
        assert "Invalid credentials" in error, f"Expected 'Invalid credentials', but got: '{error}'"
        assert "/login" in self.page.url, f"Expected to stay on login page, but URL is: {self.page.url}"



