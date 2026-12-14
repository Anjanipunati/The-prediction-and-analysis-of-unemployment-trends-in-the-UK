"""Accuracy tables and figures from outputs/forecasts.csv (run after pipeline.py)."""
import os, numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "outputs")
R = pd.read_csv(os.path.join(OUT, "forecasts.csv"), parse_dates=["origin", "target_date"])
MODELS = ["naive", "arima", "arimax", "rf", "xgb"]
def metrics(g):
    out = {}
    for m in MODELS:
        e = g[m] - g.actual
        out[(m, "RMSE")] = np.sqrt((e ** 2).mean()); out[(m, "MAE")] = e.abs().mean()
    return pd.Series(out)
overall = R.groupby("h").apply(metrics)
period = R.groupby(["period", "h"]).apply(metrics)
overall.to_csv(os.path.join(OUT, "metrics_overall.csv")); period.to_csv(os.path.join(OUT, "metrics_by_period.csv"))
pd.set_option("display.width", 200); pd.set_option("display.precision", 3)
print(overall); print(period)
rmse = R.groupby(["period", "h"]).apply(lambda g: pd.Series({m: np.sqrt(((g[m]-g.actual)**2).mean()) for m in MODELS}))
print((rmse.div(rmse.arima, axis=0)).round(2))
