def build_order_info(order_id, **kwargs):
    quantity = kwargs.get("quantity", 1)

    if type(quantity) != int:
        raise TypeError("Quantity must be an integer")

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    return {
        "order_id": order_id,
        "delivery": kwargs.get("delivery", "pickup"),
        "paid": kwargs.get("paid", False),
        "quantity": quantity,
    }
