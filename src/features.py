def build_features(df):
    df["net_cash_flow"] = (
        df["deposit_inflows"]
        + df["loan_repayments"]
        + df["interbank_in"]
        + df["treasury_maturities"]
        - df["deposit_withdrawals"]
        - df["loan_disbursements"]
        - df["interbank_out"]
        - df["operating_expenses"]
    )

    df["net_cf_lag_1"] = df["net_cash_flow"].shift(1)
    df["net_cf_lag_7"] = df["net_cash_flow"].shift(7)
    df["rolling_7_mean"] = df["net_cash_flow"].rolling(7).mean()

    return df.dropna()
