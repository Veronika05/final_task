from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class CartPage:
    """
    Класс для взаимодействия со страницей корзины интернет‑магазина.
    Предоставляет метод перехода для оформления заказа
    """

    def __init__(self, driver):
        """
        Конструктор класса CartPage.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие страницы 'Читай-город'")
    def open(self):
        """
        Открывает страницу интернет-магазина.
        """
        self.driver.get("https://www.chitai-gorod.ru/")

    @allure.step("Поиск книги по названию {book_title}")
    def search_by_title(self, book_title):
        """
        Вводит название книги в поле ввода
        :param book_title: str
        """
        search_input = self.driver.find_element(By.CSS_SELECTOR, "#app-search")
        search_input.send_keys(book_title)
        self.driver.find_element(By.CSS_SELECTOR, "[aria-label='Найти']").click()

    @allure.step("Ожидание видимости элемента с классом 'article.product-card'")
    def wait_element(self):
        self.wait.until(
            EC.visibility_of_element_located((
                By.CSS_SELECTOR,
                "article.product-card"
            ))
        )

    @allure.step("Нажатие кнопки ('Купить')")
    def add_to_cart(self):
        """
        Нажимает на кнопку "купить" для добавления товара в корзину
        """
        button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "(//article[contains(@class, 'product-card') and .//a[contains(text(), 'Белый клык')]]//button[@data-testid-button-mini-product-card='canBuy'])[1]")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()

    @allure.step("Нажатие кнопки ('Корзина')")
    def go_to_cart(self):
        """
        Осуществляет переход в корзину
        """
        self.driver.find_element(By.CSS_SELECTOR, '[aria-label="Корзина"]').click()

    @allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров")
    def wait_cart_item(self):
        self.wait.until(
                EC.visibility_of_element_located((
                    By.CSS_SELECTOR,
                    ".cart-item__content"
                ))
            )

    def get_cart_item(self):
        """
        Получает текущее количество товара в корзине
        """
        quantity_element = self.driver.find_element(By.CSS_SELECTOR, '.chg-ui-input-number__input')
        return int(quantity_element.get_attribute("value"))

    @allure.step("Изменение количества товара в корзине")
    def update_cart_item(self):
        """
        Измененяет количество товара, нажав на “+”
        """
        self.driver.find_element(By.CSS_SELECTOR, '.chg-ui-input-number__input-control--increment').click()

    @allure.step("Удаление товара из корзины")
    def delete(self):
        """
        Удаляет товары из корзины
        """
        self.driver.find_element(By.CSS_SELECTOR, "[data-testid-button-cart='clearAll']").click()

    @allure.step("Ожидание исчезновения товаров из корзины")
    def wait_delete(self):
        """Ожидает, пока товар удалится из корзины"""
        self.wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".cart-item"))
        )
