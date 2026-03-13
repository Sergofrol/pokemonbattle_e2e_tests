from selenium.webdriver import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.api_constanse import UI_TRAINER_URL


class BasePage:
    URL = UI_TRAINER_URL

    def __init__(self, driver, timeout=10, poll_frequency=0.2):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout, poll_frequency)

    def open(self, url: str):
        self.driver.get(url)

    def open_page(self):
        if not self.URL:
            raise Exception('self.URL is not set!')
        else:
            self.open(self.URL)

    def find_element(self, by_locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def find_visible_element(self, by_locator: tuple[str, str]):
        return self.wait.until(EC.visibility_of_element_located(by_locator),
                               f"Элемент по локатору {by_locator} не видим!")

    def find_invisible_element(self, by_locator: tuple[str, str]):
        return self.wait.until(EC.invisibility_of_element_located(by_locator),
                               f"Элемент по локатору {by_locator} видим!")

    def wait_invisible_elements(self, by_locator: tuple[str, str]):
        elements = self.wait.until(EC.presence_of_all_elements_located(by_locator))
        for element in elements:
            self.wait.until(EC.invisibility_of_element(element),
                            f"Элемент {element} по локатору {by_locator} не стал невидимым!")

    def find_all_visible_elements(self, by_locator: tuple[str, str]) -> list:
        return self.wait.until(EC.visibility_of_all_elements_located(by_locator),
                               f"По локатору {by_locator} нет видимых элементов")

    def find_clickable_element(self, by_locator: tuple[str, str], element_name="Элемент"):
        return self.wait.until(EC.element_to_be_clickable(by_locator),
                                         f"{element_name} по локатору {by_locator} не является кликабельным!")

    def click(self, by_locator: tuple[str, str]):
        self.find_visible_element(by_locator)
        elem = self.find_clickable_element(by_locator)
        elem.click()
        return elem

    def type(self, by_locator: tuple[str, str], text: str):
        elem = self.find_visible_element(by_locator)
        elem.clear()
        elem.send_keys(text)
        return elem

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def set_element_value_js(self, by_locator, value):
        """Установить значение элемента"""
        elem = self.find_element(by_locator)
        self.driver.execute_script("arguments[0].value = arguments[1];", elem, value)

    def focus_on_element(self, by_locator):
        actions = ActionChains(self.driver)
        element = self.find_element(by_locator)
        actions.move_to_element(element).perform()

    def should_be_loaded(self, by_locator: tuple[str, str]):
        self.find_visible_element(by_locator)
