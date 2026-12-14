"""Figures for the report (run after pipeline.py)."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "outputs", "figures"); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.size": 10})
def load(f):
    d = pd.read_csv(os.path.join(ROOT, "data", f), header=None, names=["p", "v"], dtype=str)
    m = d[d.p.str.match(r"^\d{4} [A-Z]{3}$", na=False)].copy(); m.index = pd.to_datetime(m.p, format="%Y %b")
    return pd.to_numeric(m.v)
u, v = load("MGSX.csv").loc["2001-11":"2026-08"], load("AP2Y.csv").loc["2001-11":]
R = pd.read_csv(os.path.join(ROOT, "outputs", "forecasts.csv"), parse_dates=["origin", "target_date"])
NAMES = {"naive": "Naive", "arima": "ARIMA", "arimax": "ARIMAX", "rf": "Random forest", "xgb": "XGBoost"}

# Fig 4.1 pipeline
fig, ax = plt.subplots(figsize=(9, 2.2)); ax.axis("off")
steps = ["ONS data\n(MGSX, AP2Y)", "Validation\nchecks", "Feature &\nsample prep", "Model fitting\n(4 models)",
         "Rolling-origin\nforecasts", "Metrics &\nfigures"]
for i, s in enumerate(steps):
    x = i * 1.55
    ax.add_patch(FancyBboxPatch((x, 0.2), 1.25, 0.8, boxstyle="round,pad=0.05", fc="#D9E2F3", ec="#1F3864"))
    ax.text(x + 0.625, 0.6, s, ha="center", va="center", fontsize=9)
    if i < len(steps) - 1:
        ax.annotate("", xy=(x + 1.52, 0.6), xytext=(x + 1.3, 0.6), arrowprops=dict(arrowstyle="->", color="#1F3864"))
ax.set_xlim(-0.1, 9.2); ax.set_ylim(0, 1.2)
fig.savefig(os.path.join(FIG, "fig4_1_pipeline.png"), dpi=200, bbox_inches="tight"); plt.close(fig)

# Fig 4.2 series
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.plot(u.index, u, color="#1F3864", label="Unemployment rate (%, left)")
ax.set_ylabel("Unemployment rate (%)"); ax2 = ax.twinx()
ax2.plot(v.index, v, color="#C55A11", alpha=0.8, label="Vacancies (thousands, right)"); ax2.set_ylabel("Vacancies (thousands)")
for a, b, lab in [("2008-04", "2011-12", "Financial crisis"), ("2020-03", "2021-12", "COVID-19"), ("2023-10", "2026-08", "LFS quality issues")]:
    ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color="grey", alpha=0.15)
    ax.text(pd.Timestamp(a), 8.9, lab, fontsize=8)
ax.axvline(pd.Timestamp("2015-01-01"), color="black", ls="--", lw=0.8); ax.text(pd.Timestamp("2015-02-01"), 3.4, "Test period starts", fontsize=8)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2, fontsize=8, frameon=False); ax.set_ylim(3.2, 9.3)
fig.savefig(os.path.join(FIG, "fig4_2_series.png"), dpi=200, bbox_inches="tight"); plt.close(fig)

# Fig 4.3 RMSE by horizon
M = list(NAMES); rm = R.groupby("h").apply(lambda g: pd.Series({m: np.sqrt(((g[m] - g.actual) ** 2).mean()) for m in M}))
fig, ax = plt.subplots(figsize=(8, 3.4)); w = 0.16; cols = ["#BFBFBF", "#1F3864", "#5B9BD5", "#548235", "#C55A11"]
for i, m in enumerate(M):
    ax.bar(np.arange(3) + (i - 2) * w, rm[m], w, label=NAMES[m], color=cols[i])
ax.set_xticks(range(3)); ax.set_xticklabels(["1 month", "3 months", "6 months"]); ax.set_ylabel("RMSE (percentage points)")
ax.legend(fontsize=8, frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.12))
fig.savefig(os.path.join(FIG, "fig4_3_rmse.png"), dpi=200, bbox_inches="tight"); plt.close(fig)

# Fig 4.4 COVID six-month-ahead forecasts
S = R[(R.h == 6) & (R.target_date >= "2019-07-01") & (R.target_date <= "2021-12-01")].set_index("target_date")
fig, ax = plt.subplots(figsize=(8, 3.4))
ax.plot(S.index, S.actual, color="black", lw=2, label="Actual")
for m, c, ls in [("arima", "#1F3864", "--"), ("rf", "#548235", "-"), ("xgb", "#C55A11", ":")]:
    ax.plot(S.index, S[m], color=c, ls=ls, label=NAMES[m])
ax.set_ylabel("Unemployment rate (%)"); ax.legend(fontsize=8, frameon=False)
import matplotlib.dates as mdates
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7])); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.set_xlabel("Target month (forecast made six months earlier)")
fig.savefig(os.path.join(FIG, "fig4_4_covid.png"), dpi=200, bbox_inches="tight"); plt.close(fig)
print("figures saved")
