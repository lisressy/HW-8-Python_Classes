"""
Протестируйте классы из модуля homework/models.py
"""
import pytest

from models import Product, Cart


@pytest.fixture
def product():
    return Product("book", 100, "This is a book", 1000)
@pytest.fixture()
def cart():
    return Cart()


class TestProducts:
    """
    Тестовый класс - это способ группировки ваших тестов по какой-то тематике
    Например, текущий класс группирует тесты на класс Product
    """

    def test_product_check_quantity(self, product):
        # TODO напишите проверки на метод check_quantity
        assert product.check_quantity(1000) is True
        assert product.check_quantity(1500) is False

    def test_product_buy(self, product):
        # TODO напишите проверки на метод buy
        product.buy(product.quantity)
        assert product.quantity == 0


    def test_product_buy_more_than_available(self, product):
        # TODO напишите проверки на метод buy,
        #  которые ожидают ошибку ValueError при попытке купить больше, чем есть в наличии
        with pytest.raises(ValueError):
            product.buy(product.quantity + 1)


class TestCart:
    """
    TODO Напишите тесты на методы класса Cart
        На каждый метод у вас должен получиться отдельный тест
        На некоторые методы у вас может быть несколько тестов.
        Например, негативные тесты, ожидающие ошибку (используйте pytest.raises, чтобы проверить это)
    """

    def test_add_product(self, product, cart):
        cart.add_product(product)
        assert cart.products[product] == 1

    def test_add_product_multiply(self, product, cart):
        cart.add_product(product, 2)
        assert cart.products[product] == 2


    def test_remove_product(self, product, cart):
        cart.add_product(product, 3)
        cart.remove_product(product, 2)
        assert cart.products[product] == 1

    def test_remove_product_over(self, product, cart):
        cart.add_product(product, 3)
        cart.remove_product(product, 4)
        assert cart.products == {}

    def test_remove_product_full(self, product, cart):
        cart.add_product(product, 3)
        cart.remove_product(product)
        assert cart.products == {}


    def test_clear(self, product, cart):
        cart.add_product(product, 3)
        cart.clear()
        assert cart.products == {}


    def test_get_total_price(self, product, cart):
        cart.add_product(product, 3)
        assert cart.get_total_price() == 300


    def test_buy(self, product, cart):
        cart.add_product(product, 3)
        cart.buy()
        assert product.quantity == 997

    def test_buy_failed(self, product, cart):
        cart.add_product(product, buy_count=product.quantity + 1)
        with pytest.raises(ValueError):
            cart.buy()
