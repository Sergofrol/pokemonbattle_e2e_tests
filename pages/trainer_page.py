import allure
from selenium.webdriver.common.by import By

from data.api_constanse import TRAINER_ID, UI_TRAINER_URL

from pages.base_page import BasePage


class TrainerPage(BasePage):
    URL = UI_TRAINER_URL

    CARD_TRAINER_ID = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()={TRAINER_ID}]")
    MENU_PREMIUM = (By.CLASS_NAME, "k_cart_trainer_premium")
    BUTTON_PREMIUM = (By.XPATH, ".//div[@data-qa='premium'][.//button[@id='dropdown']]")
    ACHIEVEMENTS_BEGINNER = (By.CSS_SELECTOR, ".beginning-icon.active")
    LABEL_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Premium')]")

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_buy_premium(self):
        pass

    @allure.step("Ожидаем загрузки страницы тренера")
    def should_be_loaded(self):
        self.find_visible_element(self.CARD_TRAINER_ID)
