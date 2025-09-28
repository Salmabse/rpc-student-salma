# server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Operands(BaseModel):
    x: float
    y: float

@app.post("/add")
def add(op: Operands):
    try:
        result = op.x + op.y
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/multiply")
def multiply(op: Operands):
    try:
        result = op.x * op.y
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
