from selenium.webdriver.common.by import By

from data.api_constanse import TRAINER_ID


class TrainerPageLocators:
    card_trainer_id = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()={TRAINER_ID}]")

    MENU_PREMIUM = (By.CLASS_NAME, "k_cart_trainer_premium")
    BUTTON_PREMIUM = (By.XPATH, ".//div[@data-qa='premium'][.//button[@id='dropdown']]")
    ACHIEVEMENTS_BEGINNER = (By.CSS_SELECTOR, ".beginning-icon.active")
    LABEL_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Premium')]")