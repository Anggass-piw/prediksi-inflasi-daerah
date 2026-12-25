"""Uji stasioneritas (ADF) deret IHK provinsi dan penentuan differencing."""
from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller

ROOT = Path(__file__).resolve().parents[1]


def load_ihk(path=ROOT / "data/ihk_provinsi.csv"):
    df = pd.read_csv(path, parse_dates=["date"]).sort_values(["province", "date"])
    return df


def adf_report(series, regression="c"):
    s = pd.Series(series).dropna()
    stat, pval, usedlag, nobs, crit, _ = adfuller(s, autolag="AIC", regression=regression)
    return {"stat": round(float(stat), 3), "pvalue": round(float(pval), 4), "lags": int(usedlag), "nobs": int(nobs),
            "stationary_05": bool(pval < 0.05)}


def test_all(df=None):
    if df is None:
        df = load_ihk()
    rows = []
    for prov, g in df.groupby("province"):
        log_ihk = np.log(g["ihk"].to_numpy())
        level = adf_report(log_ihk)
        diff = adf_report(np.diff(log_ihk))
        rows.append({"province": prov, "pvalue_level": level["pvalue"], "pvalue_diff": diff["pvalue"],
                     "differencing_needed": int(not level["stationary_05"]), "diff_stationary": diff["stationary_05"]})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    print(test_all().to_string(index=False))
