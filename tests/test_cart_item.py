import pytest

from exercises.cart import CartItem
from exercises.products import Product


@pytest.fixture
def product() -> Product:
    product = Product("Дрель", 150)

    return product


@pytest.mark.parametrize(
    "kwargs, expected_quantity",
    [
        ({}, 1),
        ({"quantity": 3}, 3),
    ],
)
def test_cart_item_quantity(
    product: Product, kwargs: dict[str, int], expected_quantity: int
) -> None:
    cart_item = CartItem(product, **kwargs)
    assert cart_item.product.price == product.price
    assert cart_item.quantity == expected_quantity
    assert cart_item.get_total() == product.price * expected_quantity


def test_cart_item_total_changes_when_product_price_changes(product: Product) -> None:
    cart_item = CartItem(product, 3)
    product.price = 200
    assert cart_item.get_total() == 600


def test_cart_item_preserves_product_reference(product: Product) -> None:
    cart_item = CartItem(product)
    assert cart_item.product is product


def test_cart_item_set_quantity_success(product: Product) -> None:
    old_quantity = 3
    old_price = product.price
    cart_item = CartItem(product, old_quantity)

    assert cart_item.quantity == old_quantity
    assert cart_item.product.price == old_price
    assert cart_item.get_total() == old_price * old_quantity

    new_quantity = 5
    cart_item.set_quantity(new_quantity)

    assert cart_item.quantity == new_quantity
    assert cart_item.get_total() == new_quantity * old_price
    assert cart_item.product.price == old_price


def test_cart_item_quantity_is_read_only(product: Product) -> None:
    quantity = 3
    price = product.price
    cart_item = CartItem(product, quantity)
    with pytest.raises(AttributeError):
        cart_item.quantity = 5

    assert cart_item.quantity == quantity
    assert cart_item.get_total() == price * quantity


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
def test_invalid_cart_item_quantity_preserves_state(
    product: Product, quantity: object, expected_exception: type[Exception]
) -> None:
    old_quantity = 3
    old_price = product.price
    cart_item = CartItem(product, old_quantity)
    old_total = cart_item.get_total()

    with pytest.raises(expected_exception):
        cart_item.set_quantity(quantity)

    assert cart_item.quantity == old_quantity
    assert cart_item.product.price == old_price
    assert cart_item.get_total() == old_total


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
def test_cart_item_creation_rejects_invalid_quantity(
    product: Product, quantity: object, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        CartItem(product, quantity)
