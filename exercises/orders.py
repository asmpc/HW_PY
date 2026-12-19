from exercises.products import Product


class OrderItem:
    """Represents an order item."""

    def __init__(self, name: str, price: int, quantity: int = 1) -> None:
        self.name = name
        self.price = price
        self.set_quantity(quantity)

    @property
    def quantity(self) -> int:
        return self._quantity

    def set_quantity(self, quantity: int) -> None:
        if type(quantity) is not int:
            raise TypeError("Quantity must be an integer")

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self._quantity = quantity

    def get_total(self) -> int:
        return self.price * self._quantity


class Order:
    """Represents a new order."""

    def __init__(self, products: list[Product]) -> None:
        self.snapshot_products = self.get_list_order_items(products)

    @staticmethod
    def get_list_order_items(products: list[Product]) -> list[OrderItem]:
        snapshot_products = []

        for product in products:
            snapshot_products.append(OrderItem(product.name, product.price))

        return snapshot_products

    def get_total(self) -> int:
        total = 0
        for item in self.snapshot_products:
            total += item.get_total()

        return total

    def get_list_product_names(self) -> list[str]:
        names_list = []
        for item in self.snapshot_products:
            names_list.append(item.name)

        return names_list
