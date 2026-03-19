import allure
from selenium.webdriver.common.by import By

from data.api_constanse import TRAINER_ID
from pages.base_page import BasePage


class PokemonsPage(BasePage):
    URL = BasePage.URL
    TITLE = 'Битва Покемонов'
    CARD_TRAINER_ID = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()={TRAINER_ID}]")

    def __init__(self, driver):
        super().__init__(driver)

    def should_be_loaded(self):
        self.find_visible_element(self.CARD_TRAINER_ID)

    @allure.step("Переход на карточку тренера")
    def go_to_trainer_page(self):
        self.click(self.CARD_TRAINER_ID)
