import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import allure
import time

from page.searchPage import SearchPage
from page.cartPage import CartPage


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature("Поиск книг")
@allure.title("Тест поиска книги по названию 'Белый клык'")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_by_title(driver):
    page = SearchPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'article.product-card'"):
        page.wait_element()
    with allure.step("Проверка, что появились книги"):
        results = page.driver.find_elements(By.CSS_SELECTOR, "article.product-card")
        assert len(results) > 0


@allure.feature("Поиск книг")
@allure.title("Тест поиска книг по автору 'Пушкин'")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_by_author(driver):
    page = SearchPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книг по автору 'Пушкин'"):
        page.search_by_author("Пушкин")
    with allure.step("Ожидание видимости элемента с классом 'article.product-card'"):
        page.wait_element()
    with allure.step("Проверка, что появились книги"):
        results = page.driver.find_elements(By.CSS_SELECTOR, "article.product-card")
        assert len(results) > 0


@allure.feature("Корзина")
@allure.title("Добавление книги в корзину")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_to_cart(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'article.product-card'"):
        page.wait_element()
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
        page.wait_cart_item()
    with allure.step("Проверка, что в корзине есть товары"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item__content")
        assert len(cart_items) > 0
    time.sleep(5)


@allure.feature("Корзина")
@allure.title("Тест изменения количества товара в корзине")
@allure.severity(allure.severity_level.CRITICAL)
def test_update_cart_item(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'article.product-card'"):
        page.wait_element()
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
        page.wait_cart_item()
    with allure.step("Проверка, что в корзине есть товары"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
        assert len(cart_items) > 0
    with allure.step("Получение исходного количества товара в корзине"):
        initial_quantity = page.get_cart_item()
    with allure.step("Изменение количества товара (увеличение на +1)"):
        page.update_cart_item()
    with allure.step("Проверка количества товара"):
        final_quantity = page.get_cart_item()
        assert final_quantity == initial_quantity + 1


@allure.feature("Корзина")
@allure.title("Тест удаления товара из корзины")
@allure.severity(allure.severity_level.CRITICAL)
def test_delete(driver):
    page = CartPage(driver)

    with allure.step("Открытие главной страницы"):
        page.open()
    with allure.step("Поиск книги по названию 'Белый клык'"):
        page.search_by_title("Белый клык")
    with allure.step("Ожидание видимости элемента с классом 'article.product-card'"):
        page.wait_element()
    with allure.step("Добавление книги в корзину"):
        page.add_to_cart()
    with allure.step("Переход в корзину"):
        page.go_to_cart()
    with allure.step("Ожидание загрузки корзины и видимости элемента с количеством товаров"):
        page.wait_cart_item()
    with allure.step("Проверка, что в корзине есть товары"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-item")
        assert len(cart_items) > 0
    with allure.step("Удаление товаров из корзины"):
        page.delete()
    with allure.step("Ожидание исчезновения товаров из корзины"):
        page.wait_delete()
    with allure.step("Проверка, что корзина пустая (по сообщению)"):
        empty_message = driver.find_element(
                By.CSS_SELECTOR,
                "[data-testid-text-cart='emptyMsg']")
        message_text = empty_message.text.lower()
        assert "корзина очищена" in message_text, \
            f"Ожидалось сообщение о пустой корзине, но найдено: '{message_text}'"
