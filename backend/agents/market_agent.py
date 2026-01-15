from agents.base_agent import BaseAgent
from data.market_data import fetch_nifty
from data.market_cleaning import clean_market
from data.market_simulator import simulate_market_price
from models.lstm_model import predict_price
from state import PRICE_WINDOW, PREDICTION_WINDOW


class MarketAgent(BaseAgent):
    def __init__(self):
        super().__init__("MarketAgent")

    def step(self):
        df = fetch_nifty()

        # 🟡 MARKET CLOSED / DATA UNAVAILABLE → SIMULATION MODE
        if df is None or df.empty:
            simulated_price = simulate_market_price()

            PRICE_WINDOW.append(simulated_price)
            prediction = predict_price(list(PRICE_WINDOW))
            PREDICTION_WINDOW.append(prediction)

            return {
                "price_series": list(PRICE_WINDOW),
                "prediction_series": list(PREDICTION_WINDOW),
                "current_price": simulated_price,
                "status": "SIMULATED_MARKET"
            }

        # 🟢 LIVE MARKET MODE
        df = clean_market(df)
        price = float(df["Close"].iloc[-1])

        PRICE_WINDOW.append(price)
        prediction = predict_price(list(PRICE_WINDOW))
        PREDICTION_WINDOW.append(prediction)

        return {
            "price_series": list(PRICE_WINDOW),
            "prediction_series": list(PREDICTION_WINDOW),
            "current_price": price,
            "status": "LIVE_MARKET"
        }
