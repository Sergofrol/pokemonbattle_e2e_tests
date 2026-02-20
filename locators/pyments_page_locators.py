from selenium.webdriver.common.by import By


class PaymentsPageLocators:

    card_number = (By.CSS_SELECTOR, ".card_number")
    card_date = (By.CSS_SELECTOR, ".card_date")
    card_csv = (By.CSS_SELECTOR, ".card_csv")
    card_name = (By.CSS_SELECTOR, ".card_name")
    button_payment = (By.XPATH, ".//*[contains(text(), 'Оплатить')]")
    secure_number = (By.CSS_SELECTOR, ".threeds_number")
    success_payment = (By.XPATH, ".//*[contains(text(), 'Покупка прошла успешно')]")
    button_return_to_the_store = (By.CSS_SELECTOR, ".payment_status_back")
    validation_data = (By.XPATH, ".//*[contains(text(), 'Неверный срок')]")