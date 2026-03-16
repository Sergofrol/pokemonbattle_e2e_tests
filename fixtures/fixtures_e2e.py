import sys
import os
import io
import tempfile

import pytest

from http import HTTPStatus
from pathlib import Path

import allure
import requests
from PIL import Image, ImageChops
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from dotenv import load_dotenv

from data.api_constanse import ENDPOINT_ME, ENDPOINT_CANCEL_PREMIUM, ENDPOINT_PAYMENTS
from data.card_data import VALID_CARD_PARAMS
from helpers.api_helpers import ApiSession
from pages.login_page import LoginPage


@pytest.fixture(scope="session", autouse=True)
def load_env():
    load_dotenv()


@pytest.fixture()
def driver():
    opts = Options()

    # ВКЛЮЧАЕМ headless режим
    opts.headless = True

    # Критические аргументы для Docker
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--window-size=1920,1080")

    # ДОБАВЛЯЕМ ЛОГИРОВАНИЕ
    log_file = tempfile.NamedTemporaryFile(suffix='.log', delete=False)
    opts.add_argument("--verbose")
    opts.add_argument(f"--log-path={log_file.name}")

    # Создаем сервис с логами
    service = Service(log_output=log_file.name)

    # ОБЪЯВЛЯЕМ ПЕРЕМЕННУЮ ДО БЛОКА TRY
    driver = None

    try:
        print(f"\n🔍 Создание Chrome драйвера...")
        print(f"📝 Лог будет сохранен в: {log_file.name}")

        driver = webdriver.Chrome(service=service, options=opts)
        driver.set_window_size(1920, 1080)

        # Сохраняем путь к логу
        driver.log_path = log_file.name

        yield driver

    except Exception as e:
        print(f"\n❌ Ошибка при создании драйвера: {e}")
        # Читаем лог при ошибке
        if os.path.exists(log_file.name):
            print("\n" + "=" * 60)
            print("СОДЕРЖИМОЕ ЛОГА CHROMEDRIVER:")
            print("=" * 60)
            with open(log_file.name, 'r') as f:
                print(f.read())
        raise

    finally:
        # В конце теста читаем лог
        if driver and hasattr(driver, 'log_path') and os.path.exists(driver.log_path):
            print("\n" + "=" * 60)
            print("ЛОГ CHROMEDRIVER (ПОСЛЕ ТЕСТА):")
            print("=" * 60)
            with open(driver.log_path, 'r') as f:
                print(f.read())

        # Закрываем драйвер только если он был создан
        if driver:
            driver.quit()


@pytest.fixture(scope="function")
def authorized_user(driver):
    login_page = LoginPage(driver)
    with allure.step("Открытие страницы аутентификации"):
        login_page.open_page()
    with allure.step("Аутентификация"):
        login_page.login()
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
        with allure.step(f"Проверка статус кода: {status_code_cancel_payments}"):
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
        with allure.step(f"Проверка статус кода: {status_code}"):
            assert response.status_code == HTTPStatus.OK
        body = response.json()
        assert body["message"] == "Транзакция успешна"
    yield


def hide_element(driver, locator):
    if hasattr(locator, "get_attribute"):
        elems = [locator]
    elif isinstance(locator, tuple):
        elems = driver.find_elements(*locator)
    else:
        raise Exception("Некорректный элемент/локатор!")
    for el in elems:
        driver.execute_script(
            "arguments[0].style.transition='none';"
            "arguments[0].style.opacity='0';", el
        )


@pytest.fixture
def screenshot_test(assert_snapshot, request, browser_name):
    def run(
            driver,
            name: str,
            element=None,
            threshold: float = 0.05,
            baseline_dir: str = Path(
                request.node.fspath).parent.resolve() / "__snapshots__" / browser_name / sys.platform,
            diff_dir: str = "__screenshot_diffs__",
            mask: list = None
    ):
        # Маскируем динамические элементы (опционально)
        if mask:
            for loc in mask:
                try:
                    hide_element(driver, loc)
                except Exception:
                    pass

        # снимок страницы или узла
        if element is None:  # снимок всей страницы, если элемент не указан
            png = driver.get_screenshot_as_png()
        else:
            if isinstance(element, tuple):  # поиск элемента, если указан локатор для него
                element = driver.find_element(*element)
            png = element.screenshot_as_png  # работа с WebElement напрямую, если передаём уже найденный элемент

        try:
            assert_snapshot(png, name=name, threshold=threshold)
            return
        except (AssertionError, ValueError):
            # AssertionError для отличия скриншотов, ValueError для отличия размеров элементов
            if not os.path.isdir(diff_dir):
                os.mkdir(diff_dir)

            baseline_path = os.path.join(baseline_dir, name)

            if name.lower().endswith(".png"):
                name = name[:-4]

            actual_path = os.path.join(diff_dir, f"{name}_actual.png")
            base_copy = os.path.join(diff_dir, f"{name}_baseline.png")
            diff_path = os.path.join(diff_dir, f"{name}_diff.png")

            actual = Image.open(io.BytesIO(png)).convert("RGBA")
            baseline = Image.open(baseline_path).convert("RGBA")

            actual.save(actual_path)
            baseline.save(base_copy)

            if actual.size != baseline.size:
                w = min(actual.width, baseline.width)
                h = min(actual.height, baseline.height)
                actual = actual.crop((0, 0, w, h))
                baseline = baseline.crop((0, 0, w, h))

            # подсветим различие красным цветом
            diff = ImageChops.difference(baseline, actual)
            mask_img = diff.convert("L").point(lambda v: 255 if v > 10 else 0, mode="1")
            red = Image.new("RGB", actual.size, (255, 0, 0))
            highlight = actual.convert("RGB").copy()
            highlight.paste(red, mask=mask_img)

            highlight.save(diff_path)
            pytest.fail(
                f"Snapshot mismatch for '{name}'. "
                f"See {actual_path}, {base_copy}, {diff_path}"
            )

    return run
