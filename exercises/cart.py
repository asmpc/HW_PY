from exercises.products import Product
from exercises.validators import validate_quantity


class CartItem:
    """Represents a cart item."""

    def __init__(self, product: Product, quantity: int = 1) -> None:
        self.product = product
        self.set_quantity(quantity)

    @property
    def quantity(self) -> int:
        return self._quantity

    def set_quantity(self, quantity: int) -> None:
        validate_quantity(quantity)

        self._quantity = quantity

    def get_total(self) -> int:
        return self.product.price * self.quantity
