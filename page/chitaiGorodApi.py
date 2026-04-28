import requests
from constants import token
import allure


class ChitaiGorodApi:
    """Клиент для работы с API Читай‑Город.

    Предоставляет методы для:
    - добавления товара в корзину;
    - изменения количества товара;
    - получения содержимого корзины;
    - удаления товара из корзины;
    - отправления запроса с пустым телом;
    - Добавление товара в корзину методом PATCH, вместо POST
    """

    def __init__(self, base_url: str):
        """Конструктор класса ChitaiGorodApi."""

        self.base_url = base_url
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': token,
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 YaBrowser/26.3.0.0 Safari/537.36',
            'user-id': '23685356'
        }

    @allure.step("Добавление товара в корзину по {product_id}")
    def add_to_cart(self, product_id: int,)->requests.Response:
        """
        Добавляет товар в корзину.
        :return: Статус код ответа от API
        """
        payload = {
                "id": product_id
            }
        response = requests.post(self.base_url + '/api/v1/cart/product', headers=self.headers, json=payload)
        return response

    @allure.step("Изменение количества товара в корзине")
    def update_cart(self, product_id: int, quantity: int):
        """Измененяет количества товара в корзине на +1."""
        payload = {
                "id": product_id,
                "quantity": quantity
            }
        response = requests.put(self.base_url + '/api/v1/cart', headers=self.headers, json=payload)
        return response

    @allure.step("Получение содержимого корзины")
    def get_cart(self):
        """Получает содержимого корзины."""
        response = requests.get(self.base_url + '/api/v1/cart', headers=self.headers)
        return response

    @allure.step("Удаление содержимого корзины")
    def delete_cart(self)->requests.Response:
        """Очистка корзины.
        :return: Статус код ответа от API
        """
        response = requests.delete(self.base_url + '/api/v1/cart/product/258538528', headers=self.headers)
        return response

    @allure.step("Отправление POST-запроса с пустым телом")
    def empty_body(self)->requests.Response:
        """
        Отправляет запрос с пустым телом для изменения количества товаров в корзине.
        :return: Статус код ответа от API.
        Ожидается, что в случае пустого тела запроса сервер вернет код 400.
        """
        response = requests.put(self.base_url + '/api/v1/cart', headers=self.headers)
        return response

    @allure.step("Добавление товара в корзину методом PATCH, вместо POST")
    def add_product_negative(self, product_id: int) -> requests.Response:
        """
        Отправляет некорректный запрос для добавления товара в корзину        
        :return: Статус код ответа от API.
        """
        payload = {
            "id": product_id
        }
        resp = requests.patch(self.base_url, headers=self.headers, json=payload)
        return resp
