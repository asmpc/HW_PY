def get_product_price(product: dict) -> int:
    try:
        price = product["price"]
    except KeyError:
        return 0
    else:
        if type(price) is not int:
            raise TypeError("Price must be an integer")

        if price < 0:
            raise ValueError("Price must not be negative")

        return price


class Product:
    def __init__(self, name: str, price: int):
        self.name = name
        self.price = price


class DigitalProduct(Product):
    def __init__(self, name: str, price: int, file_size_mb: int = 0):
        super().__init__(name, price)
        self.file_size_mb = file_size_mb


def create_product(
    product_class: type[Product],
    **kwargs,
) -> Product:
    return product_class(**kwargs)
