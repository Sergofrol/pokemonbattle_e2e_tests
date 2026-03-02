from asyncio.proactor_events import BaseProactorEventLoop

from selenium.webdriver.common.by import By

from data.api_constanse import UI_PAYMENT_URL
from data.card_data import CARD_NUMBER, CARD_DATE, CARD_CSV, CARD_NAME, SECURE_CODE
from pages import premium_page
from pages.base_page import BasePage
from pages.premium_page import PremiumPage


class PaymentPage(BasePage):
    URL = UI_PAYMENT_URL

    CARD_NUMBER = (By.CSS_SELECTOR, ".card_number")
    CARD_DATE = (By.CSS_SELECTOR, ".card_date")
    CARD_CSV = (By.CSS_SELECTOR, ".card_csv")
    CARD_NAME = (By.CSS_SELECTOR, ".card_name")
    BUTTON_PAYMENT = (By.XPATH, ".//*[contains(text(), 'Оплатить')]")
    SECURE_NUMBER = (By.CSS_SELECTOR, ".threeds_number")
    SUCCESS_PAYMENT = (By.XPATH, ".//*[contains(text(), 'Покупка прошла успешно')]")
    BUTTON_RETURN_TO_THE_STORE = (By.CSS_SELECTOR, ".payment_status_back")
    VALIDATION_DATA = (By.XPATH, ".//*[contains(text(), 'Неверный срок')]")
    PAGE_LOGO = (By.CLASS_NAME, "payment_header_content_logo")

    def __init__(self, driver):
        super().__init__(driver)

    def should_be_loaded(self):
        self.find_visible_element(self.PAGE_LOGO)

    def enter_card_details(self, card_number=CARD_NUMBER, card_date=CARD_DATE, card_csv=CARD_CSV,
                           card_holder=CARD_NAME):
        self.set_element_value_js(PaymentPage.CARD_NUMBER, card_number)
        self.find_element(PaymentPage.CARD_DATE)
        self.type(PaymentPage.CARD_DATE, card_date)
        self.find_invisible_element(PaymentPage.VALIDATION_DATA)
        self.type(PaymentPage.CARD_CSV, card_csv)
        self.type(PaymentPage.CARD_NAME, card_holder)
        self.click(PaymentPage.BUTTON_PAYMENT)

    def complete_payment(self, sms_code=SECURE_NUMBER):
        self.type(PaymentPage.SECURE_NUMBER, sms_code)
        self.click(PaymentPage.BUTTON_PAYMENT)

    def get_payment_result(self):
        self.find_element(PaymentPage.SUCCESS_PAYMENT)

    def go_back(self):
        self.click(PaymentPage.BUTTON_RETURN_TO_THE_STORE)
