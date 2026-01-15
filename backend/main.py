from fastapi import FastAPI
from state import LATEST_OUTPUT
import scheduler

app = FastAPI()

@app.get("/state")
def get_state():
    return LATEST_OUTPUT

