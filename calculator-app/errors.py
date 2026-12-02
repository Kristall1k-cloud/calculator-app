class CalculatorError(Exception):
    """Базовый класс ошибок калькулятора."""
    pass

class InvalidExpressionError(CalculatorError):
    """Некорректное выражение."""
    pass

class DivisionByZeroError(CalculatorError):
    """Деление на ноль."""
    pass