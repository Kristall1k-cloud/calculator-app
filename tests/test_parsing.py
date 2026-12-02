import pytest
from calculator_codes import calculate

def test_parsing_valid_expression():
    assert calculate("2+2*2") == 6

def test_parsing_parentheses():
    assert calculate("(2+2)*2") == 8

def test_parsing_invalid_expression():
    with pytest.raises(ValueError):
        calculate("2+")

def test_parsing_unsupported_char():
    with pytest.raises(ValueError):
        calculate("2+a")