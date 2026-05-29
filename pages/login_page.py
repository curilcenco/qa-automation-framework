
from locators.locators import LocatorsPage
from pages.base_page import Page

class LoginPage(Page):

    def open_main_page(self):
        self.driver.get('https://www.dice.com/')

    def open_login_page(self):
        self.driver.get('https://www.dice.com/dashboard/login')

    def enter_email(self, email):
        self.input_text(email,LocatorsPage.EMAIL_INPUT)

    def click_continue(self):
        self.click(LocatorsPage.CONTINUE_EMAIL_BUTTON)

    def enter_password(self, password):
        self.input_text(password,LocatorsPage.PASSWORD_INPUT)

    def sign_in(self):
        self.click(LocatorsPage.SIGN_IN)

    def login(self, email, password):
        self.enter_email(email)
        self.click_continue()
        self.enter_password(password)
        self.sign_in()

    def is_logged_in(self):
        return self.wait_until_visible(LocatorsPage.MENU_BUTTON)

    def open_account_menu(self):
        self.click(LocatorsPage.MENU_BUTTON)

    def logout(self):
        self.click(LocatorsPage.SIGN_OUT)

    # def is_logged_out(self):
    #     return self.verify_partial_url("/login")

    def is_logged_out(self):
        return self.wait_until_visible(LocatorsPage.EMAIL_INPUT)