import sys
from calculator_codes import calculate
from src.formatter import format_result

def run_cli():
    expression = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else input("Введите выражение: ")
    try:
        result = calculate(expression)
        print(format_result(expression, result))
    except Exception as e:
        print(f"Ошибка: {e}")