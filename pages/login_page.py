import os

from selenium.webdriver.common.by import By

from data.api_constanse import UI_BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = f"{UI_BASE_URL}/login"

    LOGIN_INPUT = (By.ID, "k_email")
    PASSWORD_INPUT = (By.ID, "k_password")
    LOGIN_BUTTON = (By.CLASS_NAME, "k_form_send_auth")

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def login(self, email: str = None, pwd: str = None):
        self.driver.find_element(*self.LOGIN_INPUT).send_keys(email or os.getenv('LOGIN'))
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(pwd or os.getenv('PASSWORD'))
        self.driver.find_element(*self.LOGIN_BUTTON).click()
