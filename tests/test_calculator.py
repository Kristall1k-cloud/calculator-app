from calculator_codes import calculate

def test_addition():
    assert calculate("2+2") == 4

def test_division():
    assert calculate("10/2") == 5

def test_priority():
    assert calculate("2+2*2") == 6