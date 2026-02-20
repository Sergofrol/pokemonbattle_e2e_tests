from selenium.webdriver.common.by import By

from data.api_constanse import TRAINER_ID


class TrainerPageLocators:
    card_trainer_id = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()={TRAINER_ID}]")

    menu_premium = (By.CLASS_NAME, "k_cart_trainer_premium")
    button_premium = (By.XPATH, ".//div[@data-qa='premium'][.//button[@id='dropdown']]")
    achievements_beginner = (By.CSS_SELECTOR, ".beginning-icon.active")
    label_premium = (By.XPATH, ".//*[contains(text(), 'Premium')]")