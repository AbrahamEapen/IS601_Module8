# tests/unit/test_calculator.py

import pytest
from typing import Union
from app.operations import add, subtract, multiply, divide

Number = Union[int, float]


# ---------------------------------------------
# Unit Tests for the 'add' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-2, -3, -5),
        (2.5, 3.5, 6.0),
        (-2.5, 3.5, 1.0),
        (0, 0, 0),
        (0, 5, 5),
        (5, 0, 5),
        (1_000_000, 2_000_000, 3_000_000),
        (-1_000_000, 1_000_000, 0),
        (0.1, 0.2, pytest.approx(0.3)),
        (1.5, -1.5, 0.0),
    ],
    ids=[
        "add_two_positive_integers",
        "add_two_negative_integers",
        "add_two_positive_floats",
        "add_negative_and_positive_float",
        "add_zeros",
        "add_zero_and_positive",
        "add_positive_and_zero",
        "add_large_integers",
        "add_cancel_to_zero",
        "add_float_precision",
        "add_opposites",
    ]
)
def test_add(a: Number, b: Number, expected: Number) -> None:
    result = add(a, b)
    assert result == expected, f"Expected add({a}, {b}) to be {expected}, but got {result}"


def test_add_returns_int_for_int_inputs():
    result = add(2, 3)
    assert isinstance(result, int), f"Expected int, got {type(result)}"


def test_add_returns_float_for_float_inputs():
    result = add(2.0, 3.0)
    assert isinstance(result, float), f"Expected float, got {type(result)}"


# ---------------------------------------------
# Unit Tests for the 'subtract' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (-5, -3, -2),
        (5.5, 2.5, 3.0),
        (-5.5, -2.5, -3.0),
        (0, 0, 0),
        (0, 5, -5),
        (5, 5, 0),
        (1_000_000, 999_999, 1),
        (0.5, 0.1, pytest.approx(0.4)),
        (-3, 3, -6),
    ],
    ids=[
        "subtract_two_positive_integers",
        "subtract_two_negative_integers",
        "subtract_two_positive_floats",
        "subtract_two_negative_floats",
        "subtract_zeros",
        "subtract_zero_minus_positive",
        "subtract_equal_values",
        "subtract_large_numbers",
        "subtract_float_precision",
        "subtract_positive_from_negative",
    ]
)
def test_subtract(a: Number, b: Number, expected: Number) -> None:
    result = subtract(a, b)
    assert result == expected, f"Expected subtract({a}, {b}) to be {expected}, but got {result}"


def test_subtract_returns_int_for_int_inputs():
    result = subtract(5, 3)
    assert isinstance(result, int), f"Expected int, got {type(result)}"


def test_subtract_returns_float_for_float_inputs():
    result = subtract(5.5, 2.5)
    assert isinstance(result, float), f"Expected float, got {type(result)}"


# ---------------------------------------------
# Unit Tests for the 'multiply' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (-2, 3, -6),
        (2.5, 4.0, 10.0),
        (-2.5, 4.0, -10.0),
        (0, 5, 0),
        (5, 0, 0),
        (0, 0, 0),
        (-3, -3, 9),
        (1_000, 1_000, 1_000_000),
        (0.1, 3, pytest.approx(0.3)),
        (1, 99, 99),
    ],
    ids=[
        "multiply_two_positive_integers",
        "multiply_negative_and_positive_integer",
        "multiply_two_positive_floats",
        "multiply_negative_float_and_positive_float",
        "multiply_zero_and_positive_integer",
        "multiply_positive_and_zero",
        "multiply_zero_and_zero",
        "multiply_two_negatives",
        "multiply_large_numbers",
        "multiply_float_precision",
        "multiply_by_one",
    ]
)
def test_multiply(a: Number, b: Number, expected: Number) -> None:
    result = multiply(a, b)
    assert result == expected, f"Expected multiply({a}, {b}) to be {expected}, but got {result}"


def test_multiply_returns_int_for_int_inputs():
    result = multiply(3, 4)
    assert isinstance(result, int), f"Expected int, got {type(result)}"


def test_multiply_returns_float_for_float_inputs():
    result = multiply(2.5, 4.0)
    assert isinstance(result, float), f"Expected float, got {type(result)}"


# ---------------------------------------------
# Unit Tests for the 'divide' Function
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (6, 3, 2.0),
        (-6, 3, -2.0),
        (6.0, 3.0, 2.0),
        (-6.0, 3.0, -2.0),
        (0, 5, 0.0),
        (1, 3, pytest.approx(0.333333, rel=1e-5)),
        (10, 4, 2.5),
        (1_000_000, 2, 500_000.0),
        (-9, -3, 3.0),
        (7, 2, 3.5),
    ],
    ids=[
        "divide_two_positive_integers",
        "divide_negative_integer_by_positive_integer",
        "divide_two_positive_floats",
        "divide_negative_float_by_positive_float",
        "divide_zero_by_positive_integer",
        "divide_into_repeating_decimal",
        "divide_into_non_integer_float",
        "divide_large_number",
        "divide_two_negatives",
        "divide_odd_result",
    ]
)
def test_divide(a: Number, b: Number, expected: float) -> None:
    result = divide(a, b)
    assert result == expected, f"Expected divide({a}, {b}) to be {expected}, but got {result}"


def test_divide_always_returns_float():
    result = divide(6, 3)
    assert isinstance(result, float), f"Expected float, got {type(result)}"


# ---------------------------------------------
# Negative Test Cases: Division by Zero
# ---------------------------------------------

def test_divide_by_zero() -> None:
    with pytest.raises(ValueError) as excinfo:
        divide(6, 0)
    assert "Cannot divide by zero!" in str(excinfo.value)


def test_divide_by_zero_float() -> None:
    with pytest.raises(ValueError) as excinfo:
        divide(6.5, 0.0)
    assert "Cannot divide by zero!" in str(excinfo.value)


def test_divide_by_zero_negative() -> None:
    with pytest.raises(ValueError) as excinfo:
        divide(-10, 0)
    assert "Cannot divide by zero!" in str(excinfo.value)
