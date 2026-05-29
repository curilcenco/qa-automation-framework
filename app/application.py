from locators.locators import LocatorsPage
from pages.base_page import Page
from pages.login_page import LoginPage
from pages.applications_page import ApplicationsPage
from pages.search_page import SearchPage
from pages.settings_page import SettingsPage


class Application:

    def __init__(self, driver):
        self.driver = driver
        self.base_page = Page(driver)
        self.login_page = LoginPage(driver)
        self.applications_page = ApplicationsPage(driver)
        self.search_page = SearchPage(driver)
        self.settings_page = SettingsPage(driver)
        self.locators = LocatorsPage()
