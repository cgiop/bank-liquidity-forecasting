from src.config import LCR_CONFIG

def compute_liquidity_metrics(df):
    required = [
        "deposit_inflows", "loan_repayments", "interbank_in",
        "treasury_maturities", "deposit_withdrawals_stressed",
        "loan_disbursements", "interbank_out", "operating_expenses"
    ]

    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = df.copy()

    df["cash_inflows"] = (
        df["deposit_inflows"]
        + df["loan_repayments"]
        + df["interbank_in"]
        + df["treasury_maturities"]
    )

    df["cash_outflows"] = (
        df["deposit_withdrawals_stressed"]
        + df["loan_disbursements"]
        + df["interbank_out"]
        + df["operating_expenses"]
    )

    df["liquidity_gap"] = df["cash_inflows"] - df["cash_outflows"]

    weights = LCR_CONFIG["hqla_weights"]
    df["hqla"] = (
        weights["deposit_inflows"] * df["deposit_inflows"]
        + weights["treasury_maturities"] * df["treasury_maturities"]
    )

    df["net_outflows_30d"] = df["cash_outflows"].rolling(30).sum()
    df["lcr"] = df["hqla"] / df["net_outflows_30d"]

    df["lcr_breach"] = df["lcr"] < LCR_CONFIG["min_lcr"]
    df["liquidity_gap_breach"] = df["liquidity_gap"] < 0

    return df
