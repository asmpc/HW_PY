def validate_quantity(quantity: int) -> None:
    if type(quantity) is not int:
        raise TypeError("Quantity must be an integer")

    if quantity <= 0:
        raise ValueError("Quantity must be positive")
