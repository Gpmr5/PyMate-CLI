import pytest

from main import calc


# Addition
def test_add():
    result = calc("add", 10, 20)
    assert result == 30


# Subtraction
def test_subtract():
    result = calc("sub", 20, 10)
    assert result == 10


# Multiplication
def test_multiply():
    result = calc("mul", 5, 6)
    assert result == 30


# Division
def test_divide():
    result = calc("div", 20, 4)
    assert result == 5


# Negative numbers
def test_negative_numbers():
    result = calc("add", -10, 5)
    assert result == -5


# Decimal numbers
def test_decimal_numbers():
    result = calc("mul", 2.5, 4)
    assert result == 10.0


# Division by zero
def test_division_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calc("div", 10, 0)


# Unknown operation
def test_unknown_operation():
    with pytest.raises(ValueError, match="Unknown operation"):
        calc("power", 2, 3)