import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager

from shop_pages import LoginPage, InventoryPage, CartPage, CheckoutPage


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


@allure.step("Авторизоваться под пользователем {username}")
def login_as_user(
    login_page: LoginPage, username: str, password: str
) -> None:
    """
    Шаг: открывает страницу и авторизуется под пользователем.

    :param login_page: объект страницы авторизации
    :param username: логин пользователя
    :param password: пароль пользователя
    :return: None
    """
    login_page.open()
    login_page.login(username, password)


@allure.step("Добавить товары в корзину")
def add_items_to_cart(inventory_page: InventoryPage) -> None:
    """
    Шаг: добавляет рюкзак, футболку и боди в корзину.

    :param inventory_page: объект страницы каталога
    :return: None
    """
    inventory_page.add_backpack()
    inventory_page.add_tshirt()
    inventory_page.add_onesie()


@allure.step("Оформить заказ с данными покупателя")
def checkout_order(
    cart_page: CartPage,
    checkout_page: CheckoutPage,
    first_name: str,
    last_name: str,
    postal_code: str,
) -> None:
    """
    Шаг: переходит в корзину, нажимает Checkout
    и заполняет форму данных.

    :param cart_page: объект страницы корзины
    :param checkout_page: объект страницы оформления заказа
    :param first_name: имя покупателя
    :param last_name: фамилия покупателя
    :param postal_code: почтовый индекс
    :return: None
    """
    cart_page.click_checkout()
    checkout_page.fill_form(first_name, last_name, postal_code)


@allure.step(
    "Проверить, что итоговая сумма заказа равна {expected_total}"
)
def check_total_price(
    checkout_page: CheckoutPage, expected_total: str
) -> None:
    """
    Шаг: проверяет, что итоговая сумма заказа
    соответствует ожидаемой.

    :param checkout_page: объект страницы оформления заказа
    :param expected_total: ожидаемая сумма заказа
    :return: None
    """
    total_price = checkout_page.get_total_price()
    assert expected_total in total_price, (
        f"Ожидалась сумма {expected_total}, "
        f"но на странице написано: {total_price}"
    )


@allure.feature("Покупка в магазине")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Оформление заказа с тремя товарами в saucedemo")
@allure.description(
    "Тест проверяет полный путь пользователя: авторизацию, добавление "
    "товаров в корзину, оформление заказа и проверку итоговой суммы."
)
def test_saucedemo_purchase(driver: WebDriver) -> None:
    """
    Проверяет сценарий покупки трёх товаров на сайте saucedemo.com.

    :param driver: экземпляр веб-драйвера Selenium
    :return: None
    """
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    login_as_user(login_page, "standard_user", "secret_sauce")
    add_items_to_cart(inventory_page)
    inventory_page.go_to_cart()
    checkout_order(
        cart_page, checkout_page, "Елизавета", "Сушенцова", "630000"
    )
    check_total_price(checkout_page, "58.29")


# Блок для запуска напрямую из PyCharm
if __name__ == "__main__":
    pytest.main(["-v", __file__])