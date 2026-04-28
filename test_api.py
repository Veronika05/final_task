import allure
from page.chitaiGorodApi import ChitaiGorodApi


@allure.feature("API Корзина")
@allure.title("Добавления книги 'Белый клык' в корзину через API")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_product_to_cart():
    api = ChitaiGorodApi(base_url="https://web-agr.chitai-gorod.ru/web")
    product_id = 2896712

    with allure.step("Добавление товара с ID {product_id} в корзину"):
        resp = api.add_to_cart(product_id)
    with allure.step("Проверка статуса ответа"):
        assert resp.status_code == 200


@allure.feature("API Корзина")
@allure.title("Изменение количества товара в корзине")
@allure.severity(allure.severity_level.CRITICAL)
def test_update_product():
    api = ChitaiGorodApi(base_url="https://web-agr.chitai-gorod.ru/web")
    product_id_1 = 2896712
    product_id_2 = 258538528
    quantity = 2

    with allure.step("Добавление товара с ID {product_id} в корзину"):
        resp = api.add_to_cart(product_id_1)
    with allure.step("Проверка статуса ответа"):
        assert resp.status_code == 200
    with allure.step("Изменение количества товара {product_id_2} на {quantity} шт."):
        resp = api.update_cart(product_id_2, quantity)
    with allure.step("Проверка статуса ответа"):
        assert resp.status_code == 200


@allure.feature("API Корзина")
@allure.title("Удаление товара из корзины")
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_product():
    api = ChitaiGorodApi(base_url="https://web-agr.chitai-gorod.ru/web")
    product_id = 2896712

    with allure.step("Добавление товара с ID {product_id} в корзину"):
        resp = api.add_to_cart(product_id)
    with allure.step("Проверка статуса ответа"):
        assert resp.status_code == 200
    with allure.step("Получение текущей корзины для проверки"):
        resp = api.get_cart()
    with allure.step("Проверка статуса ответа"):
        assert resp.status_code == 200
    with allure.step("Удаление товара из корзины"):
        resp = api.delete_cart()
    with allure.step("Проверка статуса удаления"):
        assert resp.status_code == 204


@allure.feature("API Корзина")
@allure.title("Изменение количества товара в корзине с пустым телом запроса")
@allure.severity(allure.severity_level.BLOCKER)
def test_with_empty_body():
    api = ChitaiGorodApi(base_url = "https://web-agr.chitai-gorod.ru/web")
    
    with allure.step("Отправка запроса с пустым телом"):
        resp = api.empty_body()
    with allure.step("Проверка статуса ошибки 400"):
        assert resp.status_code == 400


@allure.feature("API Корзина")
@allure.title("Добавление товара в корзину методом PATCH, вместо POST")
@allure.severity(allure.severity_level.BLOCKER)
def test_add_product_negative():
    api = ChitaiGorodApi(base_url="https://web-agr.chitai-gorod.ru/web")
    product_id = 2896712

    with allure.step("Отправка PATCH-запроса для товара {product_id}"):
        resp = api.add_product_negative(product_id)
    with allure.step("Проверка статуса"):
        assert resp.status_code == 404
