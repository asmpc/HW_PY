import pytest

from exercises.orders import OrderItem


@pytest.fixture()
def item() -> OrderItem:
    item = OrderItem(name="Дрель", price=150, quantity=3)

    return item


@pytest.mark.parametrize(
    "kwargs, expected_value",
    [
        ({"name": "Дрель", "price": 150}, 150),
        ({"name": "Дрель", "price": 150, "quantity": 3}, 450),
        ({"name": "Дрель", "price": 0, "quantity": 5}, 0),
    ],
)
def test_order_item_total(kwargs: dict[str, str | int], expected_value: int) -> None:
    item = OrderItem(**kwargs)

    assert item.get_total() == expected_value


def test_read_quantity(item: OrderItem) -> None:

    assert item.quantity == 3


def test_quantity_is_read_only(item: OrderItem) -> None:

    with pytest.raises(AttributeError):
        item.quantity = 5


@pytest.mark.parametrize(
    "quantity, expected_exception",
    [
        (0, ValueError),
        (-3, ValueError),
        (True, TypeError),
        (False, TypeError),
        (2.5, TypeError),
        ("3", TypeError),
        (None, TypeError),
    ],
)
def test_invalid_quantity_preserves_state(
    item: OrderItem,
    quantity: str | bool | float | None,
    expected_exception: type[Exception],
) -> None:

    with pytest.raises(expected_exception):
        item.set_quantity(quantity)

    assert item.quantity == 3


def test_set_quantity_success(item: OrderItem) -> None:
    item.set_quantity(5)

    assert item.quantity == 5


@pytest.mark.parametrize(
    "quantity, expected_exception",
    [
        (0, ValueError),
        (-3, ValueError),
        (True, TypeError),
        (False, TypeError),
        (2.5, TypeError),
        ("3", TypeError),
        (None, TypeError),
    ],
)
def test_order_item_creation_rejects_invalid_quantity(
    quantity: str | bool | float | None, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        OrderItem(name="Дрель", price=150, quantity=quantity)


@pytest.mark.parametrize(
    "attribute, value",
    [("name", "Дрель"), ("price", 150)],
)
def test_read_order_item_attribute(
    item: OrderItem, attribute: str, value: str | int
) -> None:

    assert getattr(item, attribute) == value


@pytest.mark.parametrize(
    "attribute, value",
    [
        ("name", "Шуруповерт"),
        ("price", 300),
    ],
)
def test_read_only_attribute_preserves_state(
    item: OrderItem, attribute: str, value: str | int
) -> None:

    old_value = getattr(item, attribute)
    with pytest.raises(AttributeError):
        setattr(item, attribute, value)

    assert getattr(item, attribute) == old_value
