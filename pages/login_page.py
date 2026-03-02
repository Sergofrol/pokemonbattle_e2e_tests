import os
import time

import allure
from dotenv import load_dotenv
from selenium.webdriver.common.by import By

from data.api_constanse import UI_TRAINER_URL
from pages.base_page import BasePage

load_dotenv()

class LoginPage(BasePage):
    URL = f"{UI_TRAINER_URL}/login"

    LOGIN_INPUT = (By.ID, "k_email")
    PASSWORD_INPUT = (By.ID, "k_password")
    LOGIN_BUTTON = (By.CLASS_NAME, "k_form_send_auth")

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def login(self, email=os.getenv('LOGIN'), pwd=os.getenv('PASSWORD')):
        self.type(self.LOGIN_INPUT, str(email))
        self.type(self.PASSWORD_INPUT, str(pwd))
        self.click(self.LOGIN_BUTTON)

    def should_be_loaded(self):
        self.find_visible_element(self.LOGIN_BUTTON)
        self.wait.until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        time.sleep(1)
