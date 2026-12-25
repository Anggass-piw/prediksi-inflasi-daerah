"""Model SARIMA untuk IHK provinsi dan prakiraan inflasi bulanan."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
ORDER = (1, 1, 1)
SEASONAL = (0, 0, 1, 12)


def fit_province(series, steps=6, order=ORDER, seasonal_order=SEASONAL):
    """series: IHK bulanan (DatetimeIndex). Mengembalikan prakiraan IHK dan inflasi m/m."""
    y = np.log(series.astype(float))
    n_test = 6
    train, test = y.iloc[:-n_test], y.iloc[-n_test:]
    model = SARIMAX(train, order=order, seasonal_order=seasonal_order, enforce_stationarity=False, enforce_invertibility=False)
    fit = model.fit(disp=False)
    pred_test = np.exp(fit.get_forecast(n_test).predicted_mean)
    mape = float(np.mean(np.abs((np.exp(test) - pred_test) / np.exp(test))) * 100)
    final = SARIMAX(y, order=order, seasonal_order=seasonal_order, enforce_stationarity=False, enforce_invertibility=False).fit(disp=False)
    fc = final.get_forecast(steps)
    idx = pd.date_range(series.index[-1] + pd.offsets.MonthBegin(1), periods=steps, freq="MS")
    ihk_fc = np.exp(fc.predicted_mean.to_numpy())
    infl = (ihk_fc / series.iloc[-1] - 1) * 100
    infl[1:] = (ihk_fc[1:] / ihk_fc[:-1] - 1) * 100
    out = pd.DataFrame({"ihk_forecast": ihk_fc.round(2), "inflation_mtm_pct": infl.round(2)}, index=idx)
    return {"forecast": out, "mape_pct": round(mape, 3), "aic": round(float(final.aic), 1)}


def forecast_all(df=None, steps=6):
    if df is None:
        df = pd.read_csv(ROOT / "data/ihk_provinsi.csv", parse_dates=["date"]).sort_values(["province", "date"])
    results = {}
    for prov, g in df.groupby("province"):
        s = g.set_index("date")["ihk"].asfreq("MS")
        results[prov] = fit_province(s, steps=steps)
    return results


if __name__ == "__main__":
    res = forecast_all()
    for prov, r in res.items():
        print(f"{prov:20s} MAPE={r['mape_pct']:.2f}% | inflasi 6 bln: {r['forecast']['inflation_mtm_pct'].round(1).tolist()}")
