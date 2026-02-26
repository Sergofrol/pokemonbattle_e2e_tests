import os

from http import HTTPStatus
import allure
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from dotenv import load_dotenv
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.api_constanse import ENDPOINT_ME, ENDPOINT_CANCEL_PREMIUM, ENDPOINT_PAYMENTS
from data.card_data import VALID_CARD_PARAMS
from helpers.api_helpers import ApiSession
from locators.login_page_locators import LoginPokemonsLocator
from locators.trainer_page_locators import TrainerPageLocators


@pytest.fixture
def driver():
    opts = Options()
    opts.headless = False
    driver = webdriver.Chrome(options=opts)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session", autouse=True)
def load_env():
    load_dotenv()


@pytest.fixture()
def authorized_user(driver):
    driver.get("https://pokemonbattle.ru/login")

    login_input = driver.find_element(*LoginPokemonsLocator.LOGIN_INPUT)
    login_input.send_keys(os.getenv("LOGIN"))
    password_input = driver.find_element(*LoginPokemonsLocator.PASSWORD_INPUT)
    password_input.send_keys(os.getenv("PASSWORD"))

    login_button = driver.find_element(*LoginPokemonsLocator.LOGIN_BUTTON)
    login_button.click()

    wait = WebDriverWait(driver, 2)
    wait.until(EC.visibility_of_element_located(TrainerPageLocators.card_trainer_id))
    assert driver.current_url == "https://pokemonbattle.ru/"

    yield driver


@pytest.fixture(scope='session')
def api_session():
    with requests.Session() as session:
        session.headers.update({"trainer_token": os.getenv("POKEMONBATTLE_TOKEN")})
        yield ApiSession(session)


@allure.title("Проверка отключение премиума")
@pytest.fixture
def prepare_not_active_premium(api_session):
    with allure.step("Запрос на проверку наличия премиума"):
        response = api_session.get(
            ENDPOINT_ME
        )
    premium = response.json()["data"][0]
    if premium["is_premium"]:
        with allure.step("Отправка запроса на отмену премиума"):
            response_cancel_payments = api_session.post(
                ENDPOINT_CANCEL_PREMIUM
            )
        status_code_cancel_payments = response_cancel_payments.status_code
        with allure.step(f"Проверка статус кода: {status_code_cancel_payments} == 200"):
            assert status_code_cancel_payments == HTTPStatus.OK
    yield
    with allure.step("Отмена премиума"):
        api_session.post(
            ENDPOINT_CANCEL_PREMIUM
        )


@allure.title("Подключение премиума")
@pytest.fixture
def prepare_active_premium(api_session):
    with allure.step("Запрос на проверку наличия премиума"):
        response = api_session.get(
            ENDPOINT_ME
        )
    premium = response.json()["data"][0]
    if not premium["is_premium"]:
        with allure.step("Запрос на покупку премиума"):
            response = api_session.post(
                ENDPOINT_PAYMENTS,
                json={
                    "order_type": "premium",
                    "details": VALID_CARD_PARAMS
                }
            )
        status_code = response.status_code
        with allure.step(f"Проверка статус кода: {status_code} == 200"):
            assert response.status_code == HTTPStatus.OK
        body = response.json()
        assert body["message"] == "Транзакция успешна"
    yield
