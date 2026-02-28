import allure

from data.api_constanse import UI_PREMIUM_PAGE_URL, UI_PAYMENT_URL, UI_PAYMENT_CONFIRMATION_URL
from data.card_data import CARD_NUMBER, CARD_DATE, CARD_CSV, CARD_NAME, SECURE_CODE

from pages.payment_page import PaymentPage
from pages.pokemons_page import PokemonsPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage


class TestE2EPokemons:


    @allure.title("Переход на страницу тренера")
    def test_page_trainers(self, driver, authorized_user):
        pokemonbattle_page = PokemonsPage(driver)
        pokemonbattle_page.open_page()
        pokemonbattle_page.should_be_loaded()
        pokemonbattle_page.go_to_trainer_page()
        with allure.step("Проверяем, что на странице тренера появилось меню с премиумом"):
            trainer_page = TrainerPage(driver)
            trainer_page.should_be_loaded()
            assert trainer_page.find_element(TrainerPage.MENU_PREMIUM)


    @allure.title("Переход на страницу покупки премиума")
    def test_page_premium(self, driver, authorized_user):
        trainer_page = TrainerPage(authorized_user)
        trainer_page.click(TrainerPage.CARD_TRAINER_ID)
        trainer_page.click(TrainerPage.BUTTON_PREMIUM)
        with allure.step("Переход на страницу премиума"):
            assert driver.current_url == UI_PREMIUM_PAGE_URL


    @allure.title("Проверка активной ачивки «Начало большого пути»")
    def test_achievements_beginner(self, driver, authorized_user):
        trainer_page = TrainerPage(authorized_user)
        trainer_page.click(TrainerPage.CARD_TRAINER_ID)
        with allure.step("Проверяем, что достижение активно"):
            assert trainer_page.find_element(TrainerPage.ACHIEVEMENTS_BEGINNER)


    @allure.title("Покупка премиума")
    def test_buy_premium(self, driver, authorized_user, prepare_not_active_premium):
        premium_page = PremiumPage(authorized_user)
        premium_page.open_page()
        premium_page.type(PremiumPage.COUNT_DAYS, "7")
        premium_page.click(PremiumPage.BUTTON_PREMIUM)
        with allure.step("Переход на страницу ввода данных карты"):
            assert driver.current_url == UI_PAYMENT_URL
        payment_page = PremiumPage(premium_page.driver)
        payment_page.set_element_value_js(PaymentPage.CARD_NUMBER, CARD_NUMBER)
        payment_page.find_element(PaymentPage.CARD_DATE)
        payment_page.type(PaymentPage.CARD_DATE, CARD_DATE)
        payment_page.find_invisible_element(PaymentPage.VALIDATION_DATA)
        payment_page.type(PaymentPage.CARD_CSV, CARD_CSV)
        payment_page.type(PaymentPage.CARD_NAME, CARD_NAME)
        payment_page.click(PaymentPage.BUTTON_PAYMENT)
        with allure.step("Переход на страницу подтверждения оплаты"):
            assert driver.current_url == UI_PAYMENT_CONFIRMATION_URL

        payment_page.type(PaymentPage.SECURE_NUMBER, SECURE_CODE)

        payment_page.click(PaymentPage.BUTTON_PAYMENT)
        with allure.step("Оплата успешна"):
            assert payment_page.find_element(PaymentPage.SUCCESS_PAYMENT)
        payment_page.click(PaymentPage.BUTTON_RETURN_TO_THE_STORE)
        with allure.step("Премимум подключен"):
            assert payment_page.find_element(PremiumPage.SUCCESS_PREMIUM)
        with allure.step("Отображается значок премиума"):
            assert payment_page.find_visible_element(TrainerPage.LABEL_PREMIUM)


    @allure.title("Отмена премиума")
    def test_cancel_premium(self, driver, authorized_user, prepare_active_premium):
        premium_page = PremiumPage(authorized_user)
        premium_page.open_page()
        premium_page.find_element(PremiumPage.PREMIUM_CONNECTED)

        premium_page.click(PremiumPage.BUTTON_CANCEL_PREMIUM)
        premium_page.find_element(PremiumPage.PRE_TITLE_PREMIUM)
        premium_page.click(PremiumPage.BUTTON_CANCEL_GO_PREMIUM)
        with allure.step("Премиум отменен"):
            assert premium_page.find_element(PremiumPage.SUCCESS_CANCEL_PREMIUM)
        with allure.step("Значок премиума не отображается"):
            assert premium_page.find_invisible_element(TrainerPage.LABEL_PREMIUM)
