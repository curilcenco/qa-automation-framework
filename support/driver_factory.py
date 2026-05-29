# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromeService
# from selenium.webdriver.firefox.service import Service as FirefoxService
# from webdriver_manager.chrome import ChromeDriverManager
# from webdriver_manager.firefox import GeckoDriverManager
#
#
# def get_driver(browser="chrome"):
#     if browser.lower() == "chrome":
#         options = webdriver.ChromeOptions()
#         options.add_argument("--start-maximized")
#
#         driver = webdriver.Chrome(
#             service=ChromeService(ChromeDriverManager().install()),
#             options=options
#         )
#         return driver
#
#     elif browser.lower() == "firefox":
#         options = webdriver.FirefoxOptions()
#         options.add_argument("--start-maximized")
#
#         driver = webdriver.Firefox(
#             service=FirefoxService(GeckoDriverManager().install()),
#             options=options
#         )
#         return driver
#
#     else:
#         raise ValueError(f"Browser '{browser}' is not supported. Use 'chrome' or 'firefox'.")