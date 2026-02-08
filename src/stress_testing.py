from src.config import STRESS_CONFIG

def apply_deposit_run_stress(df):
    shock = STRESS_CONFIG["deposit_run_shock"]

    stressed = df.copy()
    stressed["deposit_withdrawals_stressed"] = (
        stressed["deposit_withdrawals"] * shock
    )

    stressed["net_cash_flow_stressed"] = (
        stressed["net_cash_flow"]
        - (stressed["deposit_withdrawals_stressed"]
           - stressed["deposit_withdrawals"])
    )

    return stressed

