def get_risk_policy(risk_tier: int, market_condition: str = "Low") -> dict:
    risk_labels = {
        0: "Novice",
        1: "Balanced",
        2: "Expert"
    }

    policy = {
        0: {
            "Low": {
                "max_leverage": 2,
                "max_collateral_pct": 0.20,
                "starting_position_pct": 0.10,
                "maintenance_margin_pct": 0.20
            },
            "Medium": {
                "max_leverage": 2,
                "max_collateral_pct": 0.15,
                "starting_position_pct": 0.10,
                "maintenance_margin_pct": 0.20
            },
            "High": {
                "max_leverage": 1,
                "max_collateral_pct": 0.10,
                "starting_position_pct": 0.05,
                "maintenance_margin_pct": 0.25
            }
        },
        1: {
            "Low": {
                "max_leverage": 4,
                "max_collateral_pct": 0.40,
                "starting_position_pct": 0.20,
                "maintenance_margin_pct": 0.15
            },
            "Medium": {
                "max_leverage": 3,
                "max_collateral_pct": 0.30,
                "starting_position_pct": 0.15,
                "maintenance_margin_pct": 0.15
            },
            "High": {
                "max_leverage": 2,
                "max_collateral_pct": 0.20,
                "starting_position_pct": 0.10,
                "maintenance_margin_pct": 0.20
            }
        },
        2: {
            "Low": {
                "max_leverage": 5,
                "max_collateral_pct": 0.60,
                "starting_position_pct": 0.30,
                "maintenance_margin_pct": 0.10
            },
            "Medium": {
                "max_leverage": 4,
                "max_collateral_pct": 0.45,
                "starting_position_pct": 0.25,
                "maintenance_margin_pct": 0.10
            },
            "High": {
                "max_leverage": 3,
                "max_collateral_pct": 0.30,
                "starting_position_pct": 0.15,
                "maintenance_margin_pct": 0.15
            }
        }
    }

    selected = policy[risk_tier][market_condition]
    return {
        "risk_tier": risk_tier,
        "risk_label": risk_labels.get(risk_tier, "Novice"),
        "market_condition": market_condition,
        **selected
    }

def calculate_position_limits(policy: dict, available_balance: float) -> dict:
    """
    Computes absolute capital limits from policy percentages.
    """
    max_collateral = available_balance * policy["max_collateral_pct"]
    starting_collateral = max_collateral * policy["starting_position_pct"]
    max_position_size = max_collateral * policy["max_leverage"]

    return {
        **policy,
        "available_balance": available_balance,
        "max_collateral": max_collateral,
        "starting_collateral": starting_collateral,
        "max_position_size": max_position_size
    }