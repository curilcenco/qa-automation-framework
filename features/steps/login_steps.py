from behave import given, when, then
from config import USER_EMAIL, USER_PASSWORD
from time import sleep

@given('The user opens the main page')
def main_page(context):
    context.app.login_page.open_main_page()

@given('The user opens the login page')
def login_page(context):
    context.app.login_page.open_login_page()

@given('The user is logged in')
@when('The user logs in with valid credentials')
def login(context):
    context.app.login_page.login(USER_EMAIL,USER_PASSWORD)

@then('User is authenticated')
def check_login(context):
    context.app.login_page.is_logged_in()

@when('User clicks Menu')
def click_menu(context):
    context.app.login_page.open_account_menu()

@when('The user logs out')
def log_out(context):
    context.app.login_page.logout()

@then('User is logged out')
def check_logout(context):
    assert context.app.login_page.is_logged_out()