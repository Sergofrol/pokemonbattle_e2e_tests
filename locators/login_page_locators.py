from selenium.webdriver.common.by import By


class LoginPokemonsLocator:
    LOGIN_INPUT = (By.ID, "k_email")
    PASSWORD_INPUT = (By.ID, "k_password")
    LOGIN_BUTTON = (By.CLASS_NAME, "k_form_send_auth")