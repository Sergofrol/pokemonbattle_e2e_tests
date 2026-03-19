import allure
import pytest

from data.api_constanse import UI_PREMIUM_PAGE_URL, UI_PAYMENT_URL, UI_PAYMENT_CONFIRMATION_URL
from data.card_data import VALUE_CARD_NUMBER, VALUE_CARD_DATE, VALUE_CARD_CSV, VALUE_CARD_NAME, VALUE_SECURE_CODE


from pages.payment_page import PaymentPage
from pages.pokemons_page import PokemonsPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage


class TestE2EPokemons:

    @pytest.mark.ui
    @allure.title("Переход на страницу тренера")
    def test_page_trainers(self, driver, authorized_user):
        pokemonbattle_page = PokemonsPage(driver)
        with allure.step("Загрузка страницы аутентификации"):
            pokemonbattle_page.should_be_loaded()
        with allure.step("Переход на страницу тренера"):
            pokemonbattle_page.go_to_trainer_page()
        with allure.step("Проверяем, что на странице тренера появилось меню с премиумом"):
            trainer_page = TrainerPage(driver)
            trainer_page.should_be_loaded(TrainerPage.MENU_PREMIUM)
            assert trainer_page.find_visible_element(TrainerPage.MENU_PREMIUM)

    @pytest.mark.ui
    @allure.title("Переход на страницу покупки премиума")
    def test_page_premium(self, driver, authorized_user):
        trainer_page = TrainerPage(authorized_user)
        trainer_page.click(TrainerPage.CARD_TRAINER_ID)
        trainer_page.click(TrainerPage.BUTTON_PREMIUM)
        with allure.step("Переход на страницу премиума"):
            assert driver.current_url == UI_PREMIUM_PAGE_URL

    @pytest.mark.ui
    @allure.title("Проверка активной ачивки «Начало большого пути»")
    def test_achievements_beginner(self, driver, authorized_user):
        trainer_page = TrainerPage(authorized_user)
        trainer_page.click(TrainerPage.CARD_TRAINER_ID)
        with allure.step("Проверяем, что достижение активно"):
            assert trainer_page.find_element(TrainerPage.ACHIEVEMENTS_BEGINNER)
        trainer_page.focus_on_element(TrainerPage.ACHIEVEMENTS_BEGINNER)
        trainer_page.find_visible_element(TrainerPage.POP_UP_BEGINNER)
        context = trainer_page.find_all_visible_elements(TrainerPage.POP_UP_BEGINNER_CONTEXT)
        assert len(context) == 2
        assert context[0].text == "Начало большого пути"
        assert context[1].text == "Первая победа"
        assert sorted([context[0].text, context[1].text]) == sorted(["Начало большого пути", "Первая победа"])

    @allure.title("Покупка премиума")
    def test_buy_premium(self, driver, authorized_user, prepare_not_active_premium):
        premium_page = PremiumPage(authorized_user)
        premium_page.go_to_payment()
        with allure.step("Переход на страницу ввода данных карты"):
            assert driver.current_url == UI_PAYMENT_URL
        payment_page = PaymentPage(premium_page.driver)
        payment_page.enter_card_details(card_number=VALUE_CARD_NUMBER, card_date=VALUE_CARD_DATE,
                                        card_csv=VALUE_CARD_CSV,
                                        card_holder=VALUE_CARD_NAME)
        with allure.step("Переход на страницу подтверждения оплаты"):
            assert driver.current_url == UI_PAYMENT_CONFIRMATION_URL
        payment_page.complete_payment(sms_code=VALUE_SECURE_CODE)
        with allure.step("Оплата успешна"):
            payment_page.get_payment_result()
        payment_page.go_back()
        with allure.step("Премимум подключен"):
            assert premium_page.is_premium_active()
        with allure.step("Отображается значок премиума"):
            assert premium_page.check_premium_active()

    @allure.title("Отмена премиума")
    def test_cancel_premium(self, driver, authorized_user, prepare_active_premium):
        premium_page = PremiumPage(authorized_user)
        premium_page.cancel_premium()
        with allure.step("Премиум отменен"):
            assert premium_page.find_element(PremiumPage.SUCCESS_CANCEL_PREMIUM)
        with allure.step("Значок премиума не отображается"):
            assert premium_page.find_invisible_element(TrainerPage.LABEL_PREMIUM)
