from dataclasses import dataclass

from exercises.products import Product


@dataclass(frozen=True)
class OrderItemSnapshot:
    """Represents an order item snapshot."""

    name: str
    price: int
    quantity: int


class OrderItem:
    """Represents an order item."""

    def __init__(self, name: str, price: int, quantity: int = 1) -> None:
        self._name = name
        self._price = price
        self.set_quantity(quantity)

    @property
    def name(self) -> str:
        return self._name

    @property
    def price(self) -> int:
        return self._price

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
        self._snapshot_products = self.get_list_order_items(products)

    @staticmethod
    def get_list_order_items(products: list[Product]) -> list[OrderItem]:
        snapshot_products = []

        for product in products:
            snapshot_products.append(OrderItem(product.name, product.price))

        return snapshot_products

    @property
    def snapshot_products(self) -> tuple[OrderItemSnapshot, ...]:
        snapshot_items = []
        for item in self._snapshot_products:
            snapshot_item = OrderItemSnapshot(item.name, item.price, item.quantity)
            snapshot_items.append(snapshot_item)

        return tuple(snapshot_items)

    def get_total(self) -> int:
        total = 0
        for item in self._snapshot_products:
            total += item.get_total()

        return total

    def get_list_product_names(self) -> list[str]:
        names_list = []
        for item in self._snapshot_products:
            names_list.append(item.name)

        return names_list

    def set_item_quantity(self, index: int, quantity: int) -> None:
        if type(index) is not int:
            raise TypeError("Index must be an integer")

        if index < 0 or index >= len(self._snapshot_products):
            raise IndexError("Index out of range")

        self._snapshot_products[index].set_quantity(quantity)
