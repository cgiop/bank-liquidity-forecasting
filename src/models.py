from statsmodels.tsa.arima.model import ARIMA

def train_arima(series, order=(1,1,1)):
    if series.isna().any():
        raise ValueError("Series contains NaNs")

    model = ARIMA(series, order=order)
    return model.fit()

