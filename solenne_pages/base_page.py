from playwright.sync_api import Page

class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def fill_text(self, locator, text):
        self.page.locator(locator).highlight()
        self.page.locator(locator).fill(text)

    def click(self, locator):
        self.page.locator(locator).highlight()
        self.page.locator(locator).click()

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def wait_for_page_ready(self):
        self.page.wait_for_load_state("networkidle")








