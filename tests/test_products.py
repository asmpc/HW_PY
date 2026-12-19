import pytest

from exercises.products import (
    DigitalProduct,
    Product,
    create_product,
    get_product_price,
)


def test_get_product_price_exists() -> None:
    product_1 = {"name": "Дрель", "price": 150}

    result = get_product_price(product_1)

    assert result == 150


def test_get_product_price_missing() -> None:
    product_2 = {"name": "Пила"}

    result = get_product_price(product_2)

    assert result == 0


def test_negative_product_price() -> None:
    with pytest.raises(
        ValueError,
        match="Price must not be negative",
    ):
        get_product_price({"price": -10})


def test_invalid_product_price_type() -> None:
    with pytest.raises(
        TypeError,
        match="Price must be an integer",
    ):
        get_product_price({"price": True})


def test_create_digital_product():

    result = create_product(DigitalProduct, name="Книга", price=50, file_size_mb=25)

    assert type(result) == DigitalProduct
    assert result.name == "Книга"
    assert result.price == 50
    assert result.file_size_mb == 25


def test_create_product_invalid_argument():
    with pytest.raises(TypeError):
        create_product(
            Product,
            name="Дрель",
            price=50,
            file_size_mb=25,
        )


def test_create_product_missing_name():
    with pytest.raises(TypeError):
        create_product(Product)


@pytest.mark.parametrize(
    "product_class, kwargs, expected_type",
    [
        (Product, {"name": "Дрель", "price": 150}, Product),
        (
            DigitalProduct,
            {"name": "Электронная книга", "price": 50, "file_size_mb": 25},
            DigitalProduct,
        ),
    ],
)
def test_create_product(
    product_class,
    kwargs,
    expected_type,
):
    result = create_product(product_class, **kwargs)
    assert result.name == kwargs["name"]
    assert type(result) is expected_type
    assert isinstance(result, Product)
