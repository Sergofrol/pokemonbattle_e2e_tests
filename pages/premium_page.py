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

    def __init__(self, driver):
        super().__init__(driver)