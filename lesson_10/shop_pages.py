from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Класс описывает страницу авторизации интернет-магазина saucedemo."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализация страницы авторизации.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self.url = "https://www.saucedemo.com/"
        self._username_field = (By.CSS_SELECTOR, "#user-name")
        self._password_field = (By.CSS_SELECTOR, "#password")
        self._login_button = (By.CSS_SELECTOR, "#login-button")

    def open(self) -> None:
        """
        Открывает страницу авторизации в браузере.

        :return: None
        """
        self.driver.get(self.url)

    def login(self, username: str, password: str) -> None:
        """
        Выполняет авторизацию пользователя по логину и паролю.

        :param username: логин пользователя
        :param password: пароль пользователя
        :return: None
        """
        self.driver.find_element(*self._username_field).send_keys(username)
        self.driver.find_element(*self._password_field).send_keys(password)
        self.driver.find_element(*self._login_button).click()


class InventoryPage:
    """Класс описывает страницу каталога товаров (inventory)."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализация страницы каталога товаров.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self._backpack_btn = (
            By.CSS_SELECTOR,
            "#add-to-cart-sauce-labs-backpack",
        )
        self._tshirt_btn = (
            By.CSS_SELECTOR,
            "#add-to-cart-sauce-labs-bolt-t-shirt",
        )
        self._onesie_btn = (By.CSS_SELECTOR, "#add-to-cart-sauce-labs-onesie")
        self._cart_link = (By.CSS_SELECTOR, ".shopping_cart_link")

    def add_backpack(self) -> None:
        """
        Добавляет рюкзак (Sauce Labs Backpack) в корзину.

        :return: None
        """
        self.driver.find_element(*self._backpack_btn).click()

    def add_tshirt(self) -> None:
        """
        Добавляет футболку (Sauce Labs Bolt T-Shirt) в корзину.

        :return: None
        """
        self.driver.find_element(*self._tshirt_btn).click()

    def add_onesie(self) -> None:
        """
        Добавляет боди (Sauce Labs Onesie) в корзину.

        :return: None
        """
        self.driver.find_element(*self._onesie_btn).click()

    def go_to_cart(self) -> None:
        """
        Переходит в корзину по иконке корзины.

        :return: None
        """
        self.driver.find_element(*self._cart_link).click()


class CartPage:
    """Класс описывает страницу корзины товаров."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализация страницы корзины.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self._checkout_btn = (By.CSS_SELECTOR, "#checkout")

    def click_checkout(self) -> None:
        """
        Дожидается появления кнопки Checkout и нажимает её.

        :return: None
        """
        # Явно ждем, пока кнопка появится на странице,
        # прежде чем кликать по ней
        checkout_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._checkout_btn)
        )
        checkout_button.click()


class CheckoutPage:
    """Класс описывает страницу оформления заказа (checkout)."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализация страницы оформления заказа.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self._first_name_field = (By.CSS_SELECTOR, "#first-name")
        self._last_name_field = (By.CSS_SELECTOR, "#last-name")
        self._postal_code_field = (By.CSS_SELECTOR, "#postal-code")
        self._continue_button = (By.CSS_SELECTOR, "#continue")
        self._total_label = (By.CSS_SELECTOR, ".summary_total_label")

    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """
        Заполняет форму данных покупателя и переходит дальше.

        :param first_name: имя покупателя
        :param last_name: фамилия покупателя
        :param postal_code: почтовый индекс
        :return: None
        """
        self.driver.find_element(*self._first_name_field).send_keys(
            first_name
        )
        self.driver.find_element(*self._last_name_field).send_keys(
            last_name
        )
        self.driver.find_element(*self._postal_code_field).send_keys(
            postal_code
        )
        self.driver.find_element(*self._continue_button).click()

    def get_total_price(self) -> str:
        """
        Возвращает итоговую сумму заказа, отображённую на странице.

        :return: строка с итоговой суммой заказа
        """
        return self.driver.find_element(*self._total_label).text
