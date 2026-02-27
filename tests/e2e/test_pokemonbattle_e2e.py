import allure

from data.api_constanse import UI_PREMIUM_PAGE_URL, UI_PAYMENT_URL, UI_PAYMENT_CONFIRMATION_URL
from data.card_data import CARD_NUMBER, CARD_DATE, CARD_CSV, CARD_NAME, SECURE_CODE

from pages.payment_page import PaymentPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage


@allure.title("Переход на страницу тренера")
def test_page_trainers(driver, authorized_user):
    trainer_page = TrainerPage(authorized_user)
    trainer_page.click(TrainerPage.CARD_TRAINER_ID)
    with allure.step("Проверяем, что на странице тренера появилось меню с премиумом"):
        assert trainer_page.find(TrainerPage.MENU_PREMIUM)


@allure.title("Переход на страницу покупки премиума")
def test_page_premium(driver, authorized_user):
    trainer_page = TrainerPage(authorized_user)
    trainer_page.click(TrainerPage.CARD_TRAINER_ID)
    trainer_page.click(TrainerPage.BUTTON_PREMIUM)
    with allure.step("Переход на страницу премиума"):
        assert driver.current_url == UI_PREMIUM_PAGE_URL


@allure.title("Проверка активной ачивки «Начало большого пути»")
def test_achievements_beginner(driver, authorized_user):
    trainer_page = TrainerPage(authorized_user)
    trainer_page.click(TrainerPage.CARD_TRAINER_ID)
    with allure.step("Проверяем, что достижение активно"):
        assert trainer_page.find(TrainerPage.ACHIEVEMENTS_BEGINNER)


@allure.title("Покупка премиума")
def test_buy_premium(driver, authorized_user, prepare_not_active_premium):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.type(PremiumPage.COUNT_DAYS, "7")
    premium_page.click(PremiumPage.BUTTON_PREMIUM)
    with allure.step("Переход на страницу ввода данных карты"):
        assert driver.current_url == UI_PAYMENT_URL
    payment_page = PremiumPage(premium_page.driver)
    payment_page.set_element_value_js(PaymentPage.CARD_NUMBER, CARD_NUMBER)
    payment_page.find(PaymentPage.CARD_DATE)
    payment_page.type(PaymentPage.CARD_DATE, CARD_DATE)
    payment_page.check_invisible(PaymentPage.VALIDATION_DATA)
    payment_page.type(PaymentPage.CARD_CSV, CARD_CSV)
    payment_page.type(PaymentPage.CARD_NAME, CARD_NAME)
    payment_page.click(PaymentPage.BUTTON_PAYMENT)
    with allure.step("Переход на страницу подтверждения оплаты"):
        assert driver.current_url == UI_PAYMENT_CONFIRMATION_URL

    payment_page.type(PaymentPage.SECURE_NUMBER, SECURE_CODE)

    payment_page.click(PaymentPage.BUTTON_PAYMENT)
    with allure.step("Оплата успешна"):
        assert payment_page.find(PaymentPage.SUCCESS_PAYMENT)
    payment_page.click(PaymentPage.BUTTON_RETURN_TO_THE_STORE)
    with allure.step("Премимум подключен"):
        assert payment_page.find(PremiumPage.SUCCESS_PREMIUM)
    with allure.step("Отображается значок премиума"):
        assert payment_page.check_visible(TrainerPage.LABEL_PREMIUM)


@allure.title("Отмена премиума")
def test_cancel_premium(driver, authorized_user, prepare_active_premium):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.find(PremiumPage.PREMIUM_CONNECTED)

    premium_page.click(PremiumPage.BUTTON_CANCEL_PREMIUM)
    premium_page.find(PremiumPage.PRE_TITLE_PREMIUM)
    premium_page.click(PremiumPage.BUTTON_CANCEL_GO_PREMIUM)
    with allure.step("Премиум отменен"):
        assert premium_page.find(PremiumPage.SUCCESS_CANCEL_PREMIUM)
    with allure.step("Значок премиума не отображается"):
        assert premium_page.check_invisible(TrainerPage.LABEL_PREMIUM)
