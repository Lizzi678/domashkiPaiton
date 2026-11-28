from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Класс описывает страницу 'Медленный калькулятор' (slow-calculator)."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализация страницы калькулятора.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

        # Локаторы элементов страницы
        self._delay_input = (By.CSS_SELECTOR, "#delay")
        self._button_7 = (By.XPATH, "//span[text()='7']")
        self._button_plus = (By.XPATH, "//span[text()='+']")
        self._button_8 = (By.XPATH, "//span[text()='8']")
        self._button_equal = (By.XPATH, "//span[text()='=']")
        self._result = (By.CSS_SELECTOR, ".screen")

    def open(self) -> None:
        """
        Открывает страницу калькулятора в браузере.

        :return: None
        """
        self.driver.get(self.url)

    def set_delay(self, delay_value: int) -> None:
        """
        Устанавливает значение задержки вычисления в поле delay.

        :param delay_value: значение задержки в миллисекундах
        :return: None
        """
        delay_field: WebElement = self.driver.find_element(
            *self._delay_input
        )
        delay_field.clear()
        delay_field.send_keys(str(delay_value))

    def click_7(self) -> None:
        """
        Нажимает на кнопку с цифрой '7'.

        :return: None
        """
        self.driver.find_element(*self._button_7).click()

    def click_plus(self) -> None:
        """
        Нажимает на кнопку операции сложения '+'.

        :return: None
        """
        self.driver.find_element(*self._button_plus).click()

    def click_8(self) -> None:
        """
        Нажимает на кнопку с цифрой '8'.

        :return: None
        """
        self.driver.find_element(*self._button_8).click()

    def click_equal(self) -> None:
        """
        Нажимает на кнопку вычисления результата '='.

        :return: None
        """
        self.driver.find_element(*self._button_equal).click()

    def get_result(self, timeout: int = 50) -> str:
        """
        Дожидается появления результата на экране калькулятора
        и возвращает его.

        :param timeout: максимальное время ожидания результата в секундах
        :return: текст результата вычисления, отображённый на экране
        """
        # Ждем, пока на экране (.screen) появится итоговое значение "15"
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self._result, "15")
        )
        return self.driver.find_element(*self._result).text