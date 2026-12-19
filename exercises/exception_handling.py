def safe_divide(a: int, b: int) -> float | None:
    try:
        result = a / b
    except ZeroDivisionError:
        return None
    else:
        return result
    finally:
        print("Division finished")


def process_value(value: int) -> int:
    try:
        if value < 0:
            raise ValueError("Negative value")

        return value * 2

    finally:
        print("Processing finished")
