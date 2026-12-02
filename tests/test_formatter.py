from src.formatter import format_result

def test_format_result():
    assert format_result("2+2", 4) == "2+2 = 4"

def test_format_result_float():
    assert format_result("10/3", 3.3333) == "10/3 = 3.3333"