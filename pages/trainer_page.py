import allure
from selenium.webdriver.common.by import By

from data.api_constanse import TRAINER_ID, UI_TRAINER_URL, CITY

from pages.base_page import BasePage


class TrainerPage(BasePage):
    URL = UI_TRAINER_URL

    CARD_TRAINER_ID = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()={TRAINER_ID}]")
    MENU_PREMIUM = (By.CLASS_NAME, "k_cart_trainer_premium")
    BUTTON_PREMIUM = (By.XPATH, ".//div[@data-qa='premium'][.//button[@id='dropdown']]")
    ACHIEVEMENTS_BEGINNER = (By.CSS_SELECTOR, ".beginning-icon.active")
    BEGINNER_ID = (By.ID, "beginning")
    OUT_OF_BATTLES_ID = (By.ID, "out_of_battles")
    SELF_KNOCKOUT_ID = (By.ID, "self_knockout")
    MAX_LEVEL_ID = (By.ID, "max_level")
    ONE_VS_SEVEN = (By.ID, "one_vs_seven")
    FIVE_BATTLES = (By.ID, "five_battles")
    THREE_DEFENDS = (By.ID, "three_defends")
    LABEL_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Premium')]")
    CARD_TRAINER = (By.CLASS_NAME, "single_page_body_content_inner_top_list_attr")
    TRAINER_ID_IN_CARD_TRAINER = (By.XPATH, f"//div[@class='copy_number_id' and text()={TRAINER_ID}]")
    TRAINER_TOWN_IN_CARD_TRAINER = (By.XPATH, f"//*[contains(@class, 'attr_city_trainer')]/div[text()='{CITY}']")
    CARD_TRAINER_POKEBOLS_NUM = (By.XPATH,
                                 ".//div[@class='single_page_body_content_inner_top_list_attr_one']/span[contains(@class, 'one_text')]")
    CARD_TRAINER_POKEBOLS_IMG = (By.XPATH,
                                 ".//div[@class='single_page_body_content_inner_top_list_attr_one']//ul[contains(@class, 'one_slide')]")

    CARD_TRAINER_LEVEL_NUM = (By.XPATH,
                              ".//div[@class='single_page_body_content_inner_top_list_attr_one last_child']/span[contains(@class, 'one_text')]")
    CARD_TRAINER_LEVEL_IMG = (By.XPATH,
                              ".//div[@class='single_page_body_content_inner_top_list_attr_one last_child']//ul[contains(@class, 'one_slide')]")

    AVATAR = (By.CLASS_NAME, "single_page_body_avatar_img")
    POP_UP_BEGINNER = (By.ID, "achievements-popup-content")
    POP_UP_BEGINNER_CONTEXT = (By.XPATH, "//*[contains(@class, 'achievements_popup_content_')]")





    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Переходим на страницу покупки премиума")
    def go_to_buy_premium(self):
        self.click(self.MENU_PREMIUM)
