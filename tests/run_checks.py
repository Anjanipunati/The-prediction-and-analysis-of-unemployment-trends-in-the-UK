"""
Verification checks for the forecasting artefact (Chapter 3, Section 3.6).
Run after src/pipeline.py:   python tests/run_checks.py
Each check prints PASS or FAIL; the script exits with an error if any check fails.
"""
import os, sys, importlib.util
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("pipeline", os.path.join(ROOT, "src", "pipeline.py"))
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)          # loading the module also runs the data-validation asserts

results = []
def check(name, condition):
    results.append(condition)
    print(("PASS  " if condition else "FAIL  ") + name)

# 1. Data validation
check("MGSX loaded with no missing values, duplicates or gaps", len(p.u_all) == 667)
check("AP2Y loaded with no missing values, duplicates or gaps", len(p.v_all) == 305)
check("Common modelling sample has 298 monthly observations", len(p.u) == 298)
check("Lagged vacancy regressor available for every sample month", p.exog_all.reindex(p.u.index).notna().all())
check("ML feature matrix has no missing values", p.feat.notna().all().all())

# 2. Leakage: at sample origins and horizons, no training target extends past the origin
ok = True
for T in pd.date_range("2015-01-01", "2026-07-01", freq="6MS"):
    for h in p.HORIZONS:
        X, y = p.train_frame(T, h)
        ok &= (X.index.max() + p.M(h)) <= T
check("No data leakage at tested forecast origins (all horizons)", bool(ok))

# 3. Output integrity
R = pd.read_csv(os.path.join(ROOT, "outputs", "forecasts.csv"), parse_dates=["origin", "target_date"])
check("413 forecasts produced per model", len(R) == 413)
check("Forecast counts per horizon are 140 / 138 / 135",
      R.groupby("h").size().to_dict() == {1: 140, 3: 138, 6: 135})
check("No missing forecasts for any model",
      R[["naive", "arima", "arimax", "rf", "xgb"]].notna().all().all())
check("Every target date is after its forecast origin", (R.target_date > R.origin).all())

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
