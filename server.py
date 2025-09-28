# server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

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
# ===========================
# Run server when executed
# ===========================
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)   # <-- must use 0.0.0.0 and 8080
