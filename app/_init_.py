from pages.base_page import Page
from pages.login_page import LoginPage
from pages.settings_page import SettingsPage
from pages.search_page import SearchPage
from pages.applications_page import ProfilePage


class Application:

    def __init__(self, driver):
        self.driver = driver
        self.base_page = Page(driver)
        self.login_page = LoginPage(self.driver)
        self.settings_page = SettingsPage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.profile_page = ProfilePage(self.driver)