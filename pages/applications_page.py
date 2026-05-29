from locators.locators import LocatorsPage
from pages.base_page import Page
import random

class ApplicationsPage(Page):

    def select_easy_apply_job(self):
        old_windows = self.driver.window_handles
        elements = self.find_elements(LocatorsPage.SEARCH_RESULTS_EASY_APPLY)
        assert elements, "No Easy Apply jobs found"
        random_job = random.choice(elements)

        self.scroll_into_view(random_job)
        self.safe_click(random_job)
        self.wait.until(lambda d: len(d.window_handles) > len(old_windows))

        new_windows = self.driver.window_handles
        new_window = list(set(new_windows) - set(old_windows))[0]
        self.driver.switch_to.window(new_window)

    # def verify_baseline(self):
    #     text = self.wait_until_visible(LocatorsPage.BASELINE).text
    #     return int(text.replace("%", ""))

    def get_baseline(self):
        text = self.wait_until_visible(LocatorsPage.BASELINE).text
        return int(text.replace("%", ""))

    def verify_baseline(self):
        return self.get_baseline() > 1

    def easy_apply_job(self):
        self.click(LocatorsPage.EASY_APPLY)

    def file_cover_letter(self):
        self.wait_until_visible(LocatorsPage.COVER_UPLOAD_INPUT).send_keys(r"C:\path\Cover_letter_QA.docx")
        self.click(LocatorsPage.NEXT_BUTTON)

    def next_submit_button(self):
        self.click(LocatorsPage.SUBMIT_BUTTON)

    def job_applied_displayed(self):
        return self.wait_until_visible(LocatorsPage.APPLICATION_SEND).is_displayed()
