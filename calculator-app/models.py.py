from pydantic import BaseModel, Field


class CalculationRequest(BaseModel):
    """Тело запроса: выражение для вычисления."""
    expression: str = Field(
        ...,
        description="Математическое выражение, например '2 + 2 * 10'",
        examples=["2 + 2 * 10", "(5 - 3) / 2"],
    )


class CalculationResponse(BaseModel):
    """Успешный ответ: результат вычисления."""
    result: float = Field(
        ...,
        description="Численный результат вычисления выражения",
    )


class CalculationErrorResponse(BaseModel):
    """Ответ при ошибке вычисления."""
    detail: str = Field(
        ...,
        description="Описание ошибки, например 'Деление на ноль'",
        examples=["Деление на ноль", "Некорректное выражение"],
    )
