from asyncio.proactor_events import BaseProactorEventLoop

from selenium.webdriver.common.by import By

from data.api_constanse import UI_PAYMENT_URL
from pages.base_page import BasePage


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

    def __init__(self, driver):
        super().__init__(driver)
