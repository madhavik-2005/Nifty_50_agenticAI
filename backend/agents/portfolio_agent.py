from agents.base_agent import BaseAgent

class PortfolioAgent(BaseAgent):
    def __init__(self):
        super().__init__("PortfolioAgent")

    def step(self, market, sentiment, risk):
        if risk["risk"] == "HIGH":
            decision = "HOLD"
        elif sentiment["rolling_score"] > 0 and market["prediction_series"][-1] > market["current_price"]:
            decision = "BUY"
        elif sentiment["rolling_score"] < 0:
            decision = "SELL"
        else:
            decision = "HOLD"

        return {"decision": decision}
