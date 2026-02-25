from selenium.webdriver.common.by import By


class PremiumPageLocators:
    count_days = (By.CSS_SELECTOR, ".k_input_days")
    button_premium = (By.CSS_SELECTOR, ".k_buy_premium.active")
    success_premium = (By.XPATH, ".//*[contains(text(), 'Премиум успешно подключен!')]")
    success_premium2 = (By.XPATH, ".//*[contains(text(), 'Премиум подключен!')]")
    button_cancel_premium = (By.ID, "cancel-premium")
    pre_title_premium = (By.XPATH, ".//*[contains(text(), 'Вы уверены, что хотите отменить подписку?')]")
    button_cancel_go_premium = (By.ID, "cancel-go-premium")
    success_cancel_premium = (By.XPATH, ".//*[contains(text(), 'Вы отменили подписку :(')]")