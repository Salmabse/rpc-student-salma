# server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from vector_clock import VectorClock   # <--- Import your VectorClock class

app = FastAPI()

# ----- Data Models -----
class VectorClockModel(BaseModel):
    c1: int = 0
    c2: int = 0
    server: int = 0

class Operands(BaseModel):
    x: float
    y: float
    vector_clock: VectorClockModel

# ----- Initialize Server Clock -----
server_clock = VectorClock()

def merge_vector_clock(client_clock_dict):
    """Merge client vector clock into server's and return updated clock."""
    #updated_clock = server_clock.update(client_clock_dict)
    updated_clock = server_clock.update(client_clock_dict, increment_server=True)
    print(f"Updated server clock: {updated_clock}")
    return updated_clock

# ----- Endpoints -----
@app.post("/add")
def add(op: Operands):
    try:
        print(f"Received /add: {op}")
        updated_clock = merge_vector_clock(op.vector_clock.dict())
        result = op.x + op.y
        return {"result": result, "vector_clock": updated_clock}
    except Exception as e:
        print("Error in /add:", e)
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/multiply")
def multiply(op: Operands):
    try:
        print(f"Received /multiply: {op}")
        updated_clock = merge_vector_clock(op.vector_clock.dict())
        result = op.x * op.y
        return {"result": result, "vector_clock": updated_clock}
    except Exception as e:
        print("Error in /multiply:", e)
        raise HTTPException(status_code=500, detail=str(e))

# ----- Run Server -----
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
