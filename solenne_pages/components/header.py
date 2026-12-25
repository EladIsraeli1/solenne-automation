from solenne_pages.base_page import BasePage


class Header(BasePage):
    def __init__(self, page):
        super().__init__(page)

    __MENU_AREA_LINKS = "nav.navbar .navbar-nav a.nav-link"
    __MEGA_MENU_PANEL = ".mega-menu-panel"
    __MEGA_MENU_LINKS = ".mega-menu-panel a"
    __MINI_CART_BTN = "[aria-label='cart button']"
    __ACCOUNT_BUTTON = "[aria-label='Account']"
    __LOGOUT_BUTTON = "[data-test-button='logout-button']"
    __LOGO = ".col-auto > [aria-label='Logo']"
    __SEARCH_BUTTON = "[data-controller='search-drawer']"
    __SEARCH_INPUT = "#bitbag_elasticsearch_search_query"

    def main_menu_link(self, option):
        area_list = self.page.locator(self.__MENU_AREA_LINKS)
        for i in range(area_list.count()):
            title = area_list.nth(i).inner_text().strip()
            if title == option:
                area_list.nth(i).click()
                break

    def hover_main_menu(self, option):
        area_list = self.page.locator(self.__MENU_AREA_LINKS)
        for i in range(area_list.count()):
            title = area_list.nth(i).inner_text().strip()
            if title == option:
                area_list.nth(i).hover()
                break

    def select_from_mega_menu(self, main_option, sub_option):
        self.hover_main_menu(main_option)
        self.page.locator(self.__MEGA_MENU_PANEL).wait_for(state="visible")

        links = self.page.locator(self.__MEGA_MENU_LINKS)
        for i in range(links.count()):
            link = links.nth(i)
            if link.is_visible() and link.inner_text().strip() == sub_option:
                link.click()
                return
        raise ValueError(f"'{sub_option}' not found under '{main_option}'")

    def select_mini_cart(self):
        self.click(self.__MINI_CART_BTN)

    def open_account_menu(self):
        self.click(self.__ACCOUNT_BUTTON)

    def is_logged_in(self):
        self.open_account_menu()
        return self.page.locator(self.__LOGOUT_BUTTON).is_visible()

    def logout(self):
        self.click(self.__LOGOUT_BUTTON)
        self.page.locator(self.__LOGOUT_BUTTON).wait_for(state="detached")

    def click_logo(self):
        self.click(self.__LOGO)

    def search_through_bar(self, text):
        self.click(self.__SEARCH_BUTTON)
        self.fill_text(self.__SEARCH_INPUT, text)
        self.page.locator(self.__SEARCH_INPUT).press("Enter")
        self.page.wait_for_url("**/search**")


