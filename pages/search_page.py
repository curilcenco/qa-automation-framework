from pages.base_page import Page
from locators.locators import LocatorsPage

class SearchPage(Page):

    def search_field(self, title):
        self.input_text(title, LocatorsPage.SEARCH_JOB)

    def location_field(self, location):
        self.input_text(location, LocatorsPage.LOCATION_FIELD)

    def search_button(self):
        self.click(LocatorsPage.SEARCH_BUTTON)

    def search(self, title, location):
        self.search_field(title)
        self.location_field(location)
        self.search_button()

    def search_displayed(self):
        self.wait.until(lambda d: len(d.find_elements(*LocatorsPage.SEARCH_RESULTS_CONTAINER)) > 0)