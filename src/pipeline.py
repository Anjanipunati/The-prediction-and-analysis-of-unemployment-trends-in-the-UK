"""
UK unemployment forecasting pipeline (7005SCN Individual Research Project)

Compares ARIMA (benchmark), ARIMAX (lagged vacancies), random forest and XGBoost
forecasts of the UK unemployment rate (ONS series MGSX) using an expanding-window,
rolling-origin evaluation. A naive no-change forecast is reported as a reference.

Run:  python src/pipeline.py
Inputs:  data/MGSX.csv, data/AP2Y.csv  (ONS downloads, release 17 November 2026)
Outputs: outputs/*.csv and outputs/figures/*.png
"""
import os, json, time, warnings
import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA, OUT = os.path.join(ROOT, "data"), os.path.join(ROOT, "outputs")
os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)

SEED = 42
HORIZONS = [1, 3, 6]
SAMPLE_START, SAMPLE_END = "2001-11-01", "2026-08-01"
TUNE_END = "2011-12-01"            # models tuned on data up to here ...
VALID_END = "2014-12-01"           # ... and validated on origins Jan 2012 - Dec 2014
TEST_FIRST_ORIGIN = "2014-12-01"   # first test forecast targets Jan 2015 (h=1)
VAC_LAG = 6                        # ARIMAX uses vacancies lagged 6 months
M = pd.offsets.MonthBegin


# ---------------------------------------------------------------- data
def load_ons(path):
    """Read an ONS time-series CSV and return the monthly observations."""
    raw = pd.read_csv(path, header=None, names=["period", "value"], dtype=str)
    monthly = raw[raw.period.str.match(r"^\d{4} [A-Z]{3}$", na=False)].copy()
    monthly.index = pd.to_datetime(monthly.period, format="%Y %b")
    s = pd.to_numeric(monthly.value).sort_index()
    # verification checks
    assert s.notna().all(), f"missing values in {path}"
    assert not s.index.duplicated().any(), f"duplicate months in {path}"
    full = pd.date_range(s.index.min(), s.index.max(), freq="MS")
    assert len(full) == len(s), f"gaps in {path}"
    return s


u_all = load_ons(os.path.join(DATA, "MGSX.csv"))
v_all = load_ons(os.path.join(DATA, "AP2Y.csv"))
log_v = np.log(v_all)
exog_all = log_v.shift(VAC_LAG, freq="MS").rename("lv_lag6")   # known 6 months ahead

u = u_all.loc[SAMPLE_START:SAMPLE_END].asfreq("MS")
assert exog_all.reindex(u.index).notna().all()

# ML features: information available at the forecast origin only
feat = pd.DataFrame(index=u.index)
du = u_all.diff()
for k in range(6):
    feat[f"du_lag{k}"] = du.shift(k).reindex(u.index)       # recent monthly changes
feat["u_level"] = u                                           # current rate
feat["dlv3"] = log_v.diff(3).reindex(u.index)                 # 3-month vacancy growth
feat["dlv3_lag3"] = log_v.diff(3).shift(3).reindex(u.index)
assert feat.notna().all().all()


def target(h):
    """Change in the unemployment rate over the next h months."""
    return (u.shift(-h) - u).rename("y")


# ---------------------------------------------------------------- models
def arima_order(train):
    best = None
    for p in range(4):
        for q in range(3):
            try:
                aic = ARIMA(train, order=(p, 1, q)).fit().aic
                if best is None or aic < best[0]:
                    best = (aic, (p, 1, q))
            except Exception:
                pass
    return best[1]


def arima_forecasts(T, order, use_exog):
    y = u.loc[:T]
    if use_exog:
        fut = exog_all.loc[T + M(1): T + M(max(HORIZONS))].values.reshape(-1, 1)
        res = ARIMA(y, order=order, exog=exog_all.reindex(y.index)).fit()
        return res.forecast(max(HORIZONS), exog=fut).values
    return ARIMA(y, order=order).fit().forecast(max(HORIZONS)).values


def train_frame(T, h):
    """Training pairs whose target is fully observed by origin T (no leakage)."""
    last_origin = T - M(h)
    D = feat.loc[:last_origin].join(target(h)).dropna()
    assert D.index.max() + M(h) <= T, "leakage check failed"
    return D.drop(columns="y"), D.y


RF_GRID = [dict(min_samples_leaf=l, max_features=f) for l in (1, 3, 5) for f in (1.0, 0.5)]
XGB_GRID = [dict(max_depth=d, learning_rate=r, n_estimators=n)
            for d in (2, 3) for r in (0.03, 0.1) for n in (200, 400)]


def make(model, params):
    if model == "rf":
        return RandomForestRegressor(n_estimators=300, random_state=SEED, n_jobs=-1, **params)
    return XGBRegressor(subsample=0.8, random_state=SEED, n_jobs=-1, **params)


def tune(model, h):
    """Choose hyper-parameters by time-ordered validation on origins 2012-2014."""
    grid = RF_GRID if model == "rf" else XGB_GRID
    origins = pd.date_range(TUNE_END, pd.Timestamp(VALID_END) - M(h), freq="MS")
    scores = []
    for params in grid:
        errs = []
        for T in origins[::3]:                       # every third origin keeps tuning fast
            X, y = train_frame(T, h)
            pred = make(model, params).fit(X, y).predict(feat.loc[[T]])[0]
            errs.append(pred - target(h).loc[T])
        scores.append(np.sqrt(np.mean(np.square(errs))))
    return grid[int(np.argmin(scores))]


# ---------------------------------------------------------------- run
if __name__ == "__main__":
    t0 = time.time()
    order = arima_order(u.loc[:"2014-12-01"])
    best = {(m, h): tune(m, h) for m in ("rf", "xgb") for h in HORIZONS}
    config = {"arima_order": order, "tuned": {f"{m}_h{h}": p for (m, h), p in best.items()},
              "sample": [SAMPLE_START, SAMPLE_END], "n_obs": len(u)}
    print(json.dumps(config, indent=1, default=str))

    rows = []
    origins = pd.date_range(TEST_FIRST_ORIGIN, pd.Timestamp(SAMPLE_END) - M(1), freq="MS")
    for T in origins:
        fa, fx = arima_forecasts(T, order, False), arima_forecasts(T, order, True)
        for h in HORIZONS:
            tgt = T + M(h)
            if tgt > u.index[-1]:
                continue
            row = dict(origin=T, h=h, target_date=tgt, actual=u[tgt], naive=u[T],
                       arima=fa[h - 1], arimax=fx[h - 1])
            for m in ("rf", "xgb"):
                X, y = train_frame(T, h)
                row[m] = u[T] + make(m, best[(m, h)]).fit(X, y).predict(feat.loc[[T]])[0]
            rows.append(row)

    R = pd.DataFrame(rows)
    R["period"] = pd.cut(R.target_date, [pd.Timestamp("2014-12-31"), pd.Timestamp("2019-12-31"),
                         pd.Timestamp("2021-12-31"), pd.Timestamp("2026-12-31")],
                         labels=["Pre-COVID 2015-19", "COVID 2020-21", "Post-COVID 2022-26"])
    R.to_csv(os.path.join(OUT, "forecasts.csv"), index=False)
    with open(os.path.join(OUT, "config.json"), "w") as f:
        json.dump(config, f, indent=1, default=str)
    print("forecast rows:", len(R), "| runtime (s):", round(time.time() - t0))
