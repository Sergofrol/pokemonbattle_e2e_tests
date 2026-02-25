from selenium.webdriver.support import expected_conditions as EC

import allure
from selenium.webdriver.support.wait import WebDriverWait

from data.api_constanse import TRAINER_ID
from data.card_data import CARD_NUMBER, CARD_DATE, CARD_CSV, CARD_NAME, SECURE_CODE

from locators.premium_page_locators import PremiumPageLocators
from locators.pyments_page_locators import PaymentsPageLocators
from locators.trainer_page_locators import TrainerPageLocators


@allure.title("Переход на страницу тренера")
def test_page_trainers(driver, authorized_user):
    driver.find_element(*TrainerPageLocators.card_trainer_id).click()
    wait = WebDriverWait(driver, 2)
    wait.until(EC.visibility_of_element_located(TrainerPageLocators.card_trainer_id))
    assert driver.current_url == f"https://pokemonbattle.ru/trainer/{TRAINER_ID}"


@allure.title("Переход на страницу покупки премиума")
def test_page_premium(driver, authorized_user):
    driver.find_element(*TrainerPageLocators.card_trainer_id).click()
    wait = WebDriverWait(driver, 2)
    wait.until(EC.visibility_of_element_located(TrainerPageLocators.menu_premium))
    driver.find_element(*TrainerPageLocators.button_premium).click()

    assert driver.current_url == "https://pokemonbattle.ru/premium"


@allure.title("Проверка активной ачивки «Начало большого пути»")
def test_achievements_beginner(driver, authorized_user):
    driver.find_element(*TrainerPageLocators.card_trainer_id).click()
    wait = WebDriverWait(driver, 2)
    wait.until(EC.visibility_of_element_located(TrainerPageLocators.achievements_beginner))


@allure.title("Покупка премиума")
def test_buy_premium(driver, authorized_user, prepare_not_active_premium):
    driver.get("https://pokemonbattle.ru/premium")
    count_days = WebDriverWait(driver, 2).until(
        EC.presence_of_element_located(PremiumPageLocators.count_days)
    )
    count_days.send_keys(7)
    driver.find_element(*PremiumPageLocators.button_premium).click()

    assert driver.current_url == "https://pokemonbattle.ru/payment/0"
    card_number = WebDriverWait(driver, 2).until(
        EC.presence_of_element_located(PaymentsPageLocators.card_number)
    )
    driver.execute_script("arguments[0].value = arguments[1];", card_number, CARD_NUMBER)
    card_date = driver.find_element(*PaymentsPageLocators.card_date)
    card_date.click()
    card_date.send_keys(CARD_DATE)
    wait = WebDriverWait(driver, 2)
    wait.until(
        EC.invisibility_of_element_located(PaymentsPageLocators.validation_data)
    )
    card_csv = driver.find_element(*PaymentsPageLocators.card_csv)
    card_csv.send_keys(CARD_CSV)

    card_name = driver.find_element(*PaymentsPageLocators.card_name)
    card_name.send_keys(CARD_NAME)
    driver.find_element(*PaymentsPageLocators.button_payment).click()
    assert driver.current_url == "https://pokemonbattle.ru/payment_3ds"

    secure_number = driver.find_element(*PaymentsPageLocators.secure_number)
    secure_number.send_keys(SECURE_CODE)

    driver.find_element(*PaymentsPageLocators.button_payment).click()
    wait.until(
        EC.visibility_of_element_located(PaymentsPageLocators.success_payment)
    )

    driver.find_element(*PaymentsPageLocators.button_return_to_the_store).click()
    wait.until(
        EC.visibility_of_element_located(PremiumPageLocators.success_premium)
    )
    driver.find_element(*TrainerPageLocators.label_premium)


@allure.title("Отмена премиума")
def test_cancel_premium(driver, authorized_user, prepare_active_premium):
    driver.get("https://pokemonbattle.ru/premium")
    wait = WebDriverWait(driver, 2)
    wait.until(EC.visibility_of_element_located(PremiumPageLocators.success_premium2))

    driver.find_element(*PremiumPageLocators.button_cancel_premium).click()

    driver.find_element(*PremiumPageLocators.pre_title_premium)
    driver.find_element(*PremiumPageLocators.button_cancel_go_premium).click()

    driver.find_element(*PremiumPageLocators.success_cancel_premium)

    assert not driver.find_element(*TrainerPageLocators.label_premium).is_displayed()
