test_calculator.py# test_calculator.py
# The automated tests (lesson 2). Each function below is one small check.
# A tool called pytest finds every function whose name starts with "test_"
# and runs it. If any "assert" line is false, that test fails.

import pytest

from calculator import add, subtract, multiply, divide


def test_add():
    assert add(2, 2) == 4


def test_subtract():
    assert subtract(10, 3) == 7


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero_is_refused():
    # This test passes only if divide() refuses to divide by zero.
    with pytest.raises(ValueError):
        divide(1, 0)
