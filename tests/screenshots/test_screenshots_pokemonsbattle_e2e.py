import allure
import pytest

from data.card_data import TEST_DATA
from data.data_config import PREMIUM_DAYS
from pages.payment_page import PaymentPage
from pages.pokemons_page import PokemonsPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage

# --update-snapshots
@allure.suite("Скриншотные тесты 'Pokemonbattle'")
class TestScreenshotsPokemonbattle:

    @pytest.mark.skip
    @allure.title("Скриншот карточки тренера")
    def test_screenshot_card_trainer(self, authorized_user, screenshot_test):
        pokemons_page = PokemonsPage(authorized_user)
        pokemons_page.go_to_trainer_page()
        trainer_page = TrainerPage(authorized_user)
        trainer_page.find_visible_element(TrainerPage.TRAINER_ID_IN_CARD_TRAINER)
        trainer_page.find_visible_element(TrainerPage.TRAINER_TOWN_IN_CARD_TRAINER)
        screenshot_test(authorized_user,
                        name="Card_Trainer.png",
                        element=TrainerPage.CARD_TRAINER,
                        mask=[TrainerPage.CARD_TRAINER_POKEBOLS_NUM, TrainerPage.CARD_TRAINER_POKEBOLS_IMG,
                              TrainerPage.CARD_TRAINER_LEVEL_NUM, TrainerPage.CARD_TRAINER_LEVEL_IMG,
                              TrainerPage.BEGINNER_ID,
                              TrainerPage.OUT_OF_BATTLES_ID, TrainerPage.SELF_KNOCKOUT_ID, TrainerPage.MAX_LEVEL_ID,
                              TrainerPage.ONE_VS_SEVEN, TrainerPage.FIVE_BATTLES, TrainerPage.THREE_DEFENDS])

    @allure.title("Скриншоты разного количества премиум дней")
    @pytest.mark.parametrize("days", PREMIUM_DAYS)
    def test_screenshot_buy_premium(self, authorized_user, screenshot_test, days):
        pokemons_page = PokemonsPage(authorized_user)
        pokemons_page.go_to_trainer_page()

        trainer_page = TrainerPage(authorized_user)
        trainer_page.go_to_buy_premium()

        premium_page = PremiumPage(authorized_user)
        premium_page.type_and_wait_for_discount(PremiumPage.COUNT_DAYS, days)

        screenshot_test(
            authorized_user,
            name=f"Buy_premium_{days}_day.png",
            element=PremiumPage.PREMIUM_MAIN_PAGE
        )

    @pytest.mark.parametrize("scenario_name, form_data", TEST_DATA)
    @allure.title("Скриншоты невалидной формы оплаты")
    def test_screenshot_invalid_form_of_payment(self, authorized_user, screenshot_test, scenario_name, form_data):
        pokemons_page = PokemonsPage(authorized_user)
        pokemons_page.go_to_trainer_page()

        trainer_page = TrainerPage(authorized_user)
        trainer_page.go_to_buy_premium()

        premium_page = PremiumPage(authorized_user)
        premium_page.go_to_payment()


        payment_page = PaymentPage(authorized_user)

        payment_page.fill_form(form_data)
        payment_page.take_screenshot_of_payment_form(screenshot_test, scenario_name)

    @allure.title("Скриншот валидной формы оплаты")
    def test_screenshot_valid_form_of_payment(self, authorized_user, screenshot_test):
        pokemons_page = PokemonsPage(authorized_user)
        pokemons_page.go_to_trainer_page()

        trainer_page = TrainerPage(authorized_user)
        trainer_page.go_to_buy_premium()

        premium_page = PremiumPage(authorized_user)
        premium_page.go_to_payment()


        payment_page = PaymentPage(authorized_user)

        payment_page.valid_card_details()
        payment_page.take_screenshot_of_payment_form(screenshot_test, name="valid_form")
