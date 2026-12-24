import pytest

from exercises import validators


@pytest.mark.parametrize(
    "quantity",
    [1, 3, 100],
)
def test_validate_quantity_accepts_valid_values(quantity: int) -> None:
    assert validators.validate_quantity(quantity) is None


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
def test_validate_quantity_rejects_invalid_values(
    quantity: object, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        validators.validate_quantity(quantity)
