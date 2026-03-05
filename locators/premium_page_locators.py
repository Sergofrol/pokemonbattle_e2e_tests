from selenium.webdriver.common.by import By


class PremiumPageLocators:
    COUNT_DAYS = (By.CSS_SELECTOR, ".k_input_days")
    BUTTON_PREMIUM = (By.CSS_SELECTOR, ".k_buy_premium.active")
    SUCCESS_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Премиум успешно подключен!')]")
    PREMIUM_CONNECTED = (By.XPATH, ".//*[contains(text(), 'Премиум подключен!')]")
    BUTTON_CANCEL_PREMIUM = (By.ID, "cancel-premium")
    PRE_TITLE_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Вы уверены, что хотите отменить подписку?')]")
    BUTTON_CANCEL_GO_PREMIUM = (By.ID, "cancel-go-premium")
    SUCCESS_CANCEL_PREMIUM = (By.XPATH, ".//*[contains(text(), 'Вы отменили подписку :(')]")