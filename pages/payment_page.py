import time

from selenium.webdriver.common.by import By

from data.api_constanse import UI_PAYMENT_URL
from data.card_data import VALUE_CARD_NUMBER, VALUE_CARD_DATE, VALUE_CARD_CSV, VALUE_CARD_NAME
from pages.base_page import BasePage


class PaymentPage(BasePage):
    URL = UI_PAYMENT_URL

    CARD_NUMBER = (By.CSS_SELECTOR, ".card_number")
    CARD_DATE = (By.CSS_SELECTOR, ".card_date")
    CARD_CSV = (By.CSS_SELECTOR, ".card_csv")
    CARD_NAME = (By.CSS_SELECTOR, ".card_name")
    BUTTON_PAYMENT = (By.XPATH, ".//*[contains(text(), 'Оплатить')]")
    ACTIVE_BUTTON_PAYMENT = (By.XPATH, ".//button[text()='Оплатить' and not(contains(@class, 'disable'))]")
    SECURE_NUMBER = (By.CSS_SELECTOR, ".threeds_number")
    SUCCESS_PAYMENT = (By.XPATH, ".//*[contains(text(), 'Покупка прошла успешно')]")
    BUTTON_RETURN_TO_THE_STORE = (By.CSS_SELECTOR, ".payment_status_back")
    VALIDATION_DATA = (By.XPATH, ".//*[contains(text(), 'Неверный срок')]")
    PAGE_LOGO = (By.CLASS_NAME, "payment_header_content_logo")
    PAYMENT_PAGE_CONTENT = (By.CSS_SELECTOR, ".payment_page_content")
    VALIDATION_NUMBER_CARD = (By.XPATH, ".//*[contains(text(), 'Неверный номер карты')]")
    ERROR_PLACEHOLDERS = (By.XPATH, ".//*[contains(@class,'input_error')]")

    def __init__(self, driver):
        super().__init__(driver)

    def should_be_loaded(self):
        self.find_visible_element(self.PAGE_LOGO)

    def enter_card_details(self, card_number=VALUE_CARD_NUMBER, card_date=VALUE_CARD_DATE, card_csv=VALUE_CARD_CSV,
                           card_holder=VALUE_CARD_NAME):
        self.set_element_value_js(self.CARD_NUMBER, card_number)
        self.find_element(self.CARD_DATE)
        self.type(self.CARD_DATE, card_date)
        self.find_invisible_element(self.VALIDATION_DATA)
        self.type(self.CARD_CSV, card_csv)
        self.type(self.CARD_NAME, card_holder)
        self.click(PaymentPage.BUTTON_PAYMENT)

    def complete_payment(self, sms_code=SECURE_NUMBER):
        self.type(PaymentPage.SECURE_NUMBER, sms_code)
        self.click(PaymentPage.BUTTON_PAYMENT)

    def get_payment_result(self):
        self.find_element(PaymentPage.SUCCESS_PAYMENT)

    def go_back(self):
        self.click(PaymentPage.BUTTON_RETURN_TO_THE_STORE)

    def valid_card_details(self, card_number=VALUE_CARD_NUMBER, card_date=VALUE_CARD_DATE, card_csv=VALUE_CARD_CSV,
                           card_holder=VALUE_CARD_NAME):
        self.set_element_value_js(self.CARD_NUMBER, card_number)
        self.find_element(self.CARD_DATE)
        self.type(self.CARD_DATE, card_date)
        self.find_invisible_element(self.VALIDATION_DATA)
        self.type(self.CARD_CSV, card_csv)
        self.type(self.CARD_NAME, card_holder)
        self.click(self.PAYMENT_PAGE_CONTENT)
        self.wait_invisible_elements(self.ERROR_PLACEHOLDERS)
        self.find_visible_element(self.ACTIVE_BUTTON_PAYMENT)

    def take_payment_screenshot(self, screenshot_test, name):
        screenshot_test(self.driver, name=name, element=self.PAYMENT_PAGE_CONTENT)

    def wait_validate_visible(self, by_locator: tuple[str, str]):  # дожидаемся что текст ошибки виден
        self.wait.until(
            lambda d: d.find_element(*by_locator).get_attribute("style").strip() == ""
        )

    def fill_form(self, data: dict):
        if "card_number" in data:
            self.find_visible_element(self.CARD_NUMBER).send_keys(data["card_number"])
            self.wait_validate_visible(self.VALIDATION_NUMBER_CARD)

        if "expiry_date" in data:
            self.find_visible_element(self.CARD_DATE).send_keys(data["expiry_date"])
            self.wait_validate_visible(self.VALIDATION_DATA)

        if "cvv" in data:
            self.find_visible_element(self.CARD_CSV).send_keys(data["cvv"])

        if "holder" in data:
            self.find_visible_element(self.CARD_NAME).send_keys(data["holder"])

        self.click(self.PAYMENT_PAGE_CONTENT)

    def take_screenshot_of_payment_form(self, screenshot_test, name):
        """Сделать скриншот формы оплаты"""
        screenshot_test(self.driver, name=f"Screenshot_{name}.png",
                        element=self.PAYMENT_PAGE_CONTENT)
