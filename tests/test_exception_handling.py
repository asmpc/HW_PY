import pytest

from exercises.exception_handling import process_value, safe_divide


def test_safe_divide_success() -> None:
    result = safe_divide(10, 2)

    assert result == 5.0


def test_safe_divide_zero() -> None:
    result = safe_divide(10, 0)

    assert result is None


def test_safe_divide_output(capsys) -> None:
    safe_divide(10, 2)

    captured = capsys.readouterr()

    assert captured.out == "Division finished\n"


def test_safe_divide_type_error(capsys) -> None:
    with pytest.raises(TypeError):
        safe_divide("10", 2)

    captured = capsys.readouterr()

    assert captured.out == "Division finished\n"


def test_process_value_negative(capsys) -> None:
    with pytest.raises(ValueError, match="Negative value"):
        process_value(-5)

    captured = capsys.readouterr()

    assert captured.out == "Processing finished\n"


def test_process_value_success(capsys) -> None:
    result = process_value(5)

    captured = capsys.readouterr()

    assert result == 10

    assert captured.out == "Processing finished\n"
