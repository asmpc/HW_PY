import pytest

from exercises.orders import Order
from exercises.products import Product


@pytest.fixture
def products() -> list[Product]:
    products = [Product("Дрель", 150), Product("Шуруповёрт", 200), Product("Биты", 30)]

    return products


def test_order_total(products: list[Product]) -> None:

    order = Order(products)

    assert order.get_total() == 380


def test_order_total_unchanged_after_product_price_update(
    products: list[Product],
) -> None:

    order = Order(products)

    products[0].price = 200

    assert order.get_total() == 380


def test_order_name_unchanged_after_product_name_update(
    products: list[Product],
) -> None:

    order = Order(products)

    products[0].name = "Перфоратор"

    assert order.get_list_product_names() == ["Дрель", "Шуруповёрт", "Биты"]


def test_order_unchanged_after_product_addition(
    products: list[Product],
) -> None:
    order = Order(products)
    products.append(Product("Молоток", 50))

    assert order.get_total() == 380
    assert order.get_list_product_names() == ["Дрель", "Шуруповёрт", "Биты"]


def test_order_unchanged_after_product_deletion(
    products: list[Product],
) -> None:
    order = Order(products)
    del products[1]

    assert order.get_total() == 380
    assert order.get_list_product_names() == ["Дрель", "Шуруповёрт", "Биты"]


def test_order_total_changed_after_item_quantity_update(
    products: list[Product],
) -> None:
    order = Order(products)
    item = order.snapshot_products[0]
    item.set_quantity(3)
    assert order.get_total() == 680
