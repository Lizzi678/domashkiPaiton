import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager

from calculator_page import CalculatorPage


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера Chrome.

    :return: настроенный экземпляр веб-драйвера
    """
    # Настраиваем и запускаем Chrome перед тестом
    service = Service(ChromeDriverManager().install())
    chrome_driver = webdriver.Chrome(service=service)
    chrome_driver.maximize_window()

    yield chrome_driver

    # Закрываем браузер после завершения теста
    chrome_driver.quit()


@allure.step("Открыть страницу калькулятора")
def open_calculator(calc_page: CalculatorPage) -> None:
    """
    Шаг: открывает страницу калькулятора.

    :param calc_page: объект страницы калькулятора
    :return: None
    """
    calc_page.open()


@allure.step("Установить задержку вычисления: {delay} мс")
def set_calculation_delay(calc_page: CalculatorPage, delay: int) -> None:
    """
    Шаг: устанавливает значение задержки вычисления.

    :param calc_page: объект страницы калькулятора
    :param delay: значение задержки в миллисекундах
    :return: None
    """
    calc_page.set_delay(delay)


@allure.step("Выполнить вычисление 7 + 8")
def perform_calculation(calc_page: CalculatorPage) -> None:
    """
    Шаг: последовательно нажимает кнопки 7, +, 8, = для вычисления.

    :param calc_page: объект страницы калькулятора
    :return: None
    """
    calc_page.click_7()
    calc_page.click_plus()
    calc_page.click_8()
    calc_page.click_equal()


@allure.step("Проверить, что результат вычисления равен {expected_result}")
def check_result(calc_page: CalculatorPage, expected_result: str) -> None:
    """
    Шаг: проверяет, что результат на экране калькулятора
    совпадает с ожидаемым.

    :param calc_page: объект страницы калькулятора
    :param expected_result: ожидаемое значение результата
    :return: None
    """
    result = calc_page.get_result(timeout=50)
    assert result == expected_result, (
        f"Ожидался результат {expected_result}, "
        f"но калькулятор показал: {result}"
    )


@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Проверка сложения чисел 7 и 8 на медленном калькуляторе")
@allure.description(
    "Тест проверяет корректность сложения чисел 7 и 8 на странице "
    "'slow-calculator' с учетом установленной задержки вычисления."
)
def test_slow_calculator(driver: WebDriver) -> None:
    """
    Проверяет, что калькулятор с задержкой корректно
    складывает числа 7 и 8.

    :param driver: экземпляр веб-драйвера Selenium
    :return: None
    """
    # Инициализируем нашу страницу, передавая ей драйвер
    calc_page = CalculatorPage(driver)

    open_calculator(calc_page)
    set_calculation_delay(calc_page, 45)
    perform_calculation(calc_page)
    check_result(calc_page, "15")


# Блок для запуска напрямую из PyCharm
if __name__ == "__main__":
    pytest.main(["-v", __file__])