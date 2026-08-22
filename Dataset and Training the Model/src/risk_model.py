import os
import joblib
import pandas as pd
from src.risk_policy import get_risk_policy, calculate_position_limits
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "risk_model.pkl")
risk_model = joblib.load(MODEL_PATH)
def predict_risk(user_features: dict, market_condition: str = "Low", balance: float = 10000.0) -> dict:
    df = pd.DataFrame([user_features])

    if df["total_trades"].iloc[0] < 20:
        tier = 0
        label = "Novice"
        score = 35.0
    else:
        if hasattr(risk_model, "feature_names_in_"):
            df = df[risk_model.feature_names_in_]
        tier = int(risk_model.predict(df)[0])
        labels = {0: "Novice", 1: "Balanced", 2: "Expert"}
        label = labels.get(tier, "Novice")
        score = 75.0 if tier == 2 else (55.0 if tier == 1 else 35.0)
    policy = get_risk_policy(tier, market_condition)
    limits = calculate_position_limits(policy, balance)
    return {
        "risk_score": score,
        "risk_tier": tier,
        "risk_label": label,
        "market_condition": market_condition,
        "suggested_leverage": limits["max_leverage"],
        "suggested_collateral": limits["starting_collateral"],
        "max_collateral": limits["max_collateral"],
        "max_position_size": limits["max_position_size"]
    }