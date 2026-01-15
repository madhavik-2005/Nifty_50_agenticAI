from collections import deque

PRICE_WINDOW = deque(maxlen=60)
PREDICTION_WINDOW = deque(maxlen=60)
SENTIMENT_WINDOW = deque(maxlen=20)

# Latest snapshot returned to frontend
LATEST_OUTPUT = {}

# 🔹 Global shared system state (VERY IMPORTANT)
GLOBAL_STATE = {
    "market": {},
    "sentiment": {},
    "risk": {},
    "decision": {},
    "reasoning": ""
}
