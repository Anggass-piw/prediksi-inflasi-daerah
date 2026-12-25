"""Laporan prakiraan inflasi daerah: tabel peringkat dan grafik."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sarima_model import forecast_all

ROOT = Path(__file__).resolve().parents[1]


def build_report(out=ROOT / "inflasi_forecast.png"):
    df = pd.read_csv(ROOT / "data/ihk_provinsi.csv", parse_dates=["date"])
    res = forecast_all(df)
    rows = []
    for prov, r in res.items():
        fc = r["forecast"]
        rows.append({"province": prov, "inflasi_berikut_pct": fc["inflation_mtm_pct"].iloc[0],
                     "inflasi_kumulatif_6bln_pct": round(float((fc["ihk_forecast"].iloc[-1] / df[df.province == prov]["ihk"].iloc[-1] - 1) * 100), 2),
                     "mape_pct": r["mape_pct"]})
    summary = pd.DataFrame(rows).sort_values("inflasi_kumulatif_6bln_pct", ascending=False).reset_index(drop=True)
    summary.insert(0, "peringkat", summary.index + 1)
    # grafik: inflasi m/m historis 24 bulan terakhir + prakiraan untuk 4 provinsi teratas
    fig, axes = plt.subplots(2, 2, figsize=(13, 8), sharex=False)
    for ax, prov in zip(axes.ravel(), summary["province"].head(4)):
        g = df[df.province == prov].sort_values("date").set_index("date")
        infl = (g["ihk"] / g["ihk"].shift(1) - 1) * 100
        ax.plot(infl.index[-24:], infl.iloc[-24:], color="#1565c0", label="aktual")
        fc = res[prov]["forecast"]
        ax.plot(fc.index, fc["inflation_mtm_pct"], "o--", color="#c62828", label="prakiraan")
        ax.set_title(f"{prov} (MAPE {res[prov]['mape_pct']:.2f}%)", fontsize=10)
        ax.set_ylabel("Inflasi m/m (%)"); ax.grid(alpha=0.3); ax.tick_params(axis="x", rotation=25)
        ax.legend(fontsize=7)
    fig.suptitle("Prakiraan Inflasi Daerah 6 Bulan ke Depan (SARIMA)")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return summary, out


if __name__ == "__main__":
    summary, out = build_report()
    print(summary.to_string(index=False))
    print("grafik:", out)
