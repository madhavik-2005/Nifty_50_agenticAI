from agents.market_agent import MarketAgent
from agents.sentiment_agent import SentimentAgent
from agents.risk_agent import RiskAgent
from agents.portfolio_agent import PortfolioAgent
from agents.reasoning_agent import ReasoningAgent
from state import GLOBAL_STATE


def run_system():
    # 1️⃣ Market agent always runs
    market = MarketAgent().step()
    GLOBAL_STATE["market"] = market

    # 🚨 MARKET CLOSED → SKIP NLP
    if market.get("status") == "NO_MARKET_DATA":
        GLOBAL_STATE["sentiment"] = {
            "sentiment_series": [],
            "status": "SKIPPED_MARKET_CLOSED"
        }

        GLOBAL_STATE["decision"] = {
            "decision": "WAIT"
        }

        GLOBAL_STATE["risk"] = {
            "risk": "LOW"
        }

        GLOBAL_STATE["reasoning"] = (
            "Market is closed. System is running in simulation mode "
            "using last available data."
        )
        return

    # 2️⃣ Only run heavy agents when market is OPEN
    sentiment = SentimentAgent().step()
    risk = RiskAgent(sentiment).step()
    decision = PortfolioAgent(market, sentiment, risk).step()
    reasoning = ReasoningAgent(market, sentiment, risk, decision).step()

    GLOBAL_STATE.update({
        "sentiment": sentiment,
        "risk": risk,
        "decision": decision,
        "reasoning": reasoning
    })
