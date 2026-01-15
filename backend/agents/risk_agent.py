import numpy as np
from agents.base_agent import BaseAgent
from state import PRICE_WINDOW

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__("RiskAgent")

    def step(self):
        if len(PRICE_WINDOW) < 10:
            return {"risk": "UNKNOWN"}

        vol = np.std(np.diff(PRICE_WINDOW))
        return {"risk": "HIGH" if vol > 0.01 else "LOW"}
