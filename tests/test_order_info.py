import pytest

from exercises.order_info import build_order_info


def test_default_quantity():
    assert build_order_info(125)["quantity"] == 1


def test_invalid_type_quantity():
    with pytest.raises(
        TypeError,
        match="Quantity must be an integer",
    ):
        build_order_info(125, quantity="3")


def test_type_int_quantity():

    quantity = build_order_info(125, quantity=3)["quantity"]

    assert quantity == 3


def test_boolean_quantity_is_rejected():

    with pytest.raises(
        TypeError,
        match="Quantity must be an integer",
    ):
        build_order_info(125, quantity=True)


@pytest.mark.parametrize("quantity", [0, -1, -10])
def test_invalid_quantity(quantity):
    with pytest.raises(
        ValueError,
        match="Quantity must be positive",
    ):
        build_order_info(125, quantity=quantity)


@pytest.mark.parametrize(
    "expected_quantity, kwargs", [(1, {}), (3, {"quantity": 3}), (10, {"quantity": 10})]
)
def test_order_quantity(expected_quantity, kwargs) -> None:
    assert build_order_info(125, **kwargs)["quantity"] == expected_quantity


@pytest.mark.parametrize(
    "kwargs, expected_delivery",
    [
        ({}, "pickup"),
        ({"delivery": "courier"}, "courier"),
    ],
)
def test_order_delivery(kwargs: dict, expected_delivery: str) -> None:
    assert build_order_info(125, **kwargs)["delivery"] == expected_delivery


@pytest.mark.parametrize(
    "quantity, expected_exception",
    [
        (0, ValueError),
        (-5, ValueError),
        ("3", TypeError),
        (True, TypeError),
    ],
)
def test_invalid_order_quantity(
    quantity: object, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        build_order_info(125, quantity=quantity)
