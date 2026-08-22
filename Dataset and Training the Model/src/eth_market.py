import numpy as np
import pandas as pd

def calculate_market_condition(eth_price: float, returns: float, rolling_volatility: float, volume: float) -> str:
    max_volatility = 0.02
    max_return = 0.05
    max_volume = 15000.0
    vol_risk = min(rolling_volatility / max_volatility, 1.0)
    movement_risk = min(abs(returns) / max_return, 1.0)
    vol_risk_component = min(volume / max_volume, 1.0)
    market_risk = (0.50 * vol_risk) + (0.30 * movement_risk) + (0.20 * vol_risk_component)
    if market_risk < 0.33:
        return "Low"
    elif market_risk < 0.66:
        return "Medium"
    else:
        return "High"