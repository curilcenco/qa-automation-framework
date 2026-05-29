from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from app.application import Application

def before_all(context):
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.implicitly_wait(0)
    context.driver.set_page_load_timeout(20)
    context.app = Application(context.driver)

def before_scenario(context, scenario):
    context.driver.delete_all_cookies()
    context.driver.get("https://www.dice.com")

def after_all(context):
    context.driver.quit()