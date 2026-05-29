from selenium.webdriver.common import by
from selenium.webdriver.common.by import By

class LocatorsPage:

    EMAIL_INPUT = (By.CSS_SELECTOR, "input")
    CONTINUE_EMAIL_BUTTON = (By.CSS_SELECTOR, "[data-testid='sign-in-button']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[autocomplete='current-password']")
    SIGN_IN = (By.CSS_SELECTOR, "[data-testid='submit-password']")
    MENU_BUTTON = (By.CSS_SELECTOR, "nav[aria-label='Account'] button")
    SIGN_OUT = (By.CSS_SELECTOR, "button[role='menuitem']")
    LOGGED_IN = (By.CSS_SELECTOR, "div[role='menu']")
    LOGGED_OUT = (By.XPATH, "//button[.//span[normalize-space()='Log back in']]")
    SEARCH_JOB = (By.CSS_SELECTOR, "[aria-label='Job title, skill, company, keyword']")
    LOCATION_FIELD = (By.CSS_SELECTOR, "[aria-label='Location Field']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "[data-testid ='job-search-search-bar-search-button']")
    SEARCH_RESULTS_CONTAINER = (By.CSS_SELECTOR, "[data-testid='job-search-results-container']")
    SEARCH_RESULTS_EASY_APPLY = (By.XPATH, "//a[.//span[contains(normalize-space(), 'Easy Apply')]]")
    BASELINE = (By.XPATH, "//*[local-name()='text' and contains(., '%')]")
    EASY_APPLY = (By.CSS_SELECTOR, "[data-testid='apply-button']")
    COVER_UPLOAD_INPUT = (By.CSS_SELECTOR, "[type='file']")
    COVER_UPLOADED = (By.CSS_SELECTOR, "svg[aria-hidden='true']")
    COVER_UPLOAD_BUTTON = (By.CSS_SELECTOR, "[type='submit']" )
    TEXT_DANGER = (By.XPATH, "//span[contains(text(), '*')]")
    NEXT_BUTTON = (By.CSS_SELECTOR, "[type='submit']")
    SUBMIT_BUTTON = (By.XPATH, "//button[.//span[text()='Submit']]")
    APPLICATION_SEND = (By.CSS_SELECTOR, "[data-testid='job-application-success-card']")

