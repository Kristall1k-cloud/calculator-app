import pytest
from calculator_codes import calculate

def test_addition():
    assert calculate("2+3") == 5

def test_subtraction():
    assert calculate("10-4") == 6

def test_multiplication():
    assert calculate("3*4") == 12

def test_division():
    assert calculate("8/2") == 4

def test_division_by_zero():
    with pytest.raises(ValueError):
        calculate("1/0")

def test_power():
    assert calculate("2**3") == 8

def test_negative_numbers():
    assert calculate("-5+3") == -2

def test_combined_operations():
    assert calculate("2+3*4-6/2") == 11