from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class Page:

    def __init__(self, driver):
        self.driver = driver
        self.base_url = 'https://www.dice.com/'
        self.wait = WebDriverWait(self.driver, 10)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_until_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    # def input_text(self, text, locator):
    #     element = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
    #     element.clear()
    #     element.send_keys(text)

    def input_text(self, text, locator):
        element = self.wait_until_visible(locator)
        element.clear()
        element.send_keys(text)

    def verify_partial_url(self, expected_partial_url):
        return self.wait.until(EC.url_contains(expected_partial_url),
            message=f"URL does not contain {expected_partial_url}")

    # def verify_partial_url(self, expected_partial_url):
    #     return self.wait.until(EC.url_contains(expected_partial_url))

    def switch_to_new_window(self, old_window):
        self.wait.until(lambda d: len(d.window_handles) > 1)
        new_window = next(w for w in self.driver.window_handles if w != old_window)
        self.driver.switch_to.window(new_window)

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",element)

    def safe_click(self, locator):
        try:
            self.click(locator)
        except Exception:
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].click();", element)