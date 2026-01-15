import numpy as np
from state import PRICE_WINDOW


def simulate_market_price():
    """
    Simulate realistic price movement when market is closed.
    """
    if len(PRICE_WINDOW) == 0:
        base_price = 22000.0
    else:
        base_price = PRICE_WINDOW[-1]

    noise = np.random.normal(0, base_price * 0.001)
    return round(base_price + noise, 2)
