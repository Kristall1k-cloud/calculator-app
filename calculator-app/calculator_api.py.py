from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from calculator_codes import calculate

app = FastAPI(title="Calculator API")

class CalcRequest(BaseModel):
    expression: str

@app.post("/calculate")
def calculate_endpoint(req: CalcRequest):
    try:
        result = calculate(req.expression)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))