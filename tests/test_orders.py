from dataclasses import FrozenInstanceError

import pytest

from exercises.orders import Order, OrderItemSnapshot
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
    order.set_item_quantity(0, 3)
    assert order.get_total() == 680


def test_snapshot_products_returns_tuple(
    products: list[Product],
) -> None:
    order = Order(products)

    snapshot = order.snapshot_products

    assert type(snapshot) is tuple
    assert len(snapshot) == 3

    for item in snapshot:
        assert isinstance(item, OrderItemSnapshot)


def test_snapshot_products_is_read_only(
    products: list[Product],
) -> None:
    order = Order(products)
    with pytest.raises(AttributeError):
        order.snapshot_products = []


def test_snapshot_products_cannot_be_cleared(products: list[Product]) -> None:
    order = Order(products)

    with pytest.raises(AttributeError):
        order.snapshot_products.clear()

    assert order.get_total() == 380
    assert len(order.snapshot_products) == 3


@pytest.mark.parametrize(
    "index, expected_exception",
    [
        (-1, IndexError),
        (3, IndexError),
        (100, IndexError),
        (True, TypeError),
        (False, TypeError),
        (None, TypeError),
        (1.5, TypeError),
        ("1", TypeError),
    ],
)
def test_invalid_item_index_preserves_order_state(
    products: list[Product],
    index: object,
    expected_exception: type[Exception],
) -> None:
    order = Order(products)

    with pytest.raises(expected_exception):
        order.set_item_quantity(index, 5)

    for item in order.snapshot_products:
        assert item.quantity == 1

    assert order.get_total() == 380


@pytest.mark.parametrize(
    "quantity, expected_exception",
    [
        (0, ValueError),
        (-3, ValueError),
        (True, TypeError),
        (False, TypeError),
        (None, TypeError),
        (2.5, TypeError),
        ("3", TypeError),
    ],
)
def test_invalid_item_quantity_preserves_order_state(
    products: list[Product],
    quantity: object,
    expected_exception: type[Exception],
) -> None:
    order = Order(products)

    with pytest.raises(expected_exception):
        order.set_item_quantity(0, quantity)

    for item in order.snapshot_products:
        assert item.quantity == 1

    assert order.get_total() == 380


@pytest.mark.parametrize(
    "attribute, value",
    [("name", "Перфоратор"), ("price", 500), ("quantity", 10)],
)
def test_order_item_snapshots_are_frozen(
    products: list[Product], attribute: str, value: str | int
) -> None:
    order = Order(products)
    snapshot = order.snapshot_products[0]
    old_value = getattr(snapshot, attribute)
    with pytest.raises(FrozenInstanceError):
        setattr(snapshot, attribute, value)

    assert old_value == getattr(snapshot, attribute)
    assert old_value == getattr(order.snapshot_products[0], attribute)
    assert order.get_total() == 380


def test_snapshot_remains_unchanged_after_order_update(products: list[Product]) -> None:
    order = Order(products)
    old_snapshot = order.snapshot_products[0]
    order.set_item_quantity(0, 3)
    new_snapshot = order.snapshot_products[0]
    assert old_snapshot.quantity == 1
    assert new_snapshot.quantity == 3
    assert order.get_total() == 680
