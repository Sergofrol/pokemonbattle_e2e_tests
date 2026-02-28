from selenium.webdriver.common.by import By

from data.api_constanse import UI_PREMIUM_PAGE_URL
from pages.base_page import BasePage


class PremiumPage(BasePage):
    URL = UI_PREMIUM_PAGE_URL

    COUNT_DAYS = (By.CSS_SELECTOR, ".k_input_days")
    BUTTON_PREMIUM = (By.CSS_SELECTOR, ".k_buy_premium.active")
    SUCCESS_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Премиум успешно подключен!')]")
    PREMIUM_CONNECTED = (By.XPATH, ".//*[contains(text(), 'Премиум подключен!')]")
    BUTTON_CANCEL_PREMIUM = (By.ID, "cancel-premium")
    PRE_TITLE_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Вы уверены, что хотите отменить подписку?')]")
    BUTTON_CANCEL_GO_PREMIUM = (By.ID, "cancel-go-premium")
    SUCCESS_CANCEL_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Вы отменили подписку :(')]")
    PREMIUM_MAIN_PAGE = (By.CLASS_NAME, "k_page_main_premium")

    def __init__(self, driver):
        super().__init__(driver)

    def should_be_loaded(self):
        self.find_visible_element(self.PREMIUM_MAIN_PAGE)

    def go_to_payment(self):
        pass

    def buy_premium(self, card_details=None):
        pass

    def is_premium_active(self):
        pass

    def check_premium_active(self):
        pass

    def cancel_premium(self):
        pass
