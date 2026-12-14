# Forecasting UK Unemployment: Classical vs Machine Learning Approaches

Forecasting UK unemployment using ARIMA, ARIMAX, Random Forest, and XGBoost models with expanding-window rolling-origin evaluation (Jan 2015 – Aug 2026).

## 1. Repository Structure

| Path | Contents |
|------|----------|
| `README.md` | This file |
| `requirements.txt` | Python packages and versions |
| `run_in_colab.ipynb` | Google Colab notebook (run everything in cloud) |
| `data/MGSX.csv` | ONS unemployment rate, aged 16+, seasonally adjusted (%) |
| `data/AP2Y.csv` | ONS UK vacancies, total (thousands) |
| `src/pipeline.py` | Data validation, model tuning and rolling-origin forecasts |
| `src/evaluate.py` | Accuracy measures (RMSE, MAE) overall and by period |
| `src/figures.py` | Figures used in the report (publication-quality) |
| `tests/run_checks.py` | Verification checks (data, leakage, output integrity) |
| `outputs/forecasts.csv` | All test forecasts (413 per model) |
| `outputs/metrics_overall.csv` | RMSE and MAE by forecast horizon |
| `outputs/metrics_by_period.csv` | RMSE and MAE by period and horizon |
| `outputs/config.json` | Selected ARIMA order and tuned ML settings |
| `outputs/figures/` | Figures 4.1–4.4 (PNG images) |

## 2. Data

| File | ONS Series | Description | Monthly Coverage |
|------|-----------|-------------|------------------|
| `data/MGSX.csv` | MGSX | Unemployment rate, aged 16+, seasonally adjusted (%) | Feb 1971 – Aug 2026 |
| `data/AP2Y.csv` | AP2Y | UK vacancies, total (thousands) | May 2001 – Sep 2026 |

**Source:** ONS labour market release of 17 November 2026, downloaded on 25 November 2026.
- https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsx/lms
- https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ap2y/lms

**Licence:** Contains public sector information licensed under the Open Government Licence v3.0. Data are aggregate and contain no personal information.

**Data Labels:** Both series are rolling three-month averages labelled by their middle month. For example, 2026 AUG in MGSX refers to July–September 2026.

**Data Vintage:** ONS revises its data. Results in this repository relate to the November 2026 release; rerunning with newer downloads may give slightly different figures.

## 3. Method Summary

- **Sample:** November 2001 – August 2026 (298 monthly observations), common to all models.
- **Models:**
  - **Naive** – no-change forecast (reference only)
  - **ARIMA(1,1,1)** – classical benchmark; order selected by AIC on data to December 2014
  - **ARIMAX** – ARIMA(1,1,1) plus log vacancies lagged six months
  - **Random Forest** – predict the change in unemployment over the horizon from recent changes, the current rate and vacancy growth; tuned on validation origins 2012–2014
  - **XGBoost** – same features as Random Forest; tuned on validation origins 2012–2014
- **Evaluation:** Expanding-window rolling origin. At each month from December 2014, every model is re-estimated using only data available at that point and forecasts 1, 3 and 6 months ahead.
- **Accuracy Measures:** RMSE and MAE, overall and for pre-COVID (2015–19), COVID (2020–21) and post-COVID (2022–26) periods.

Full justification is given in the main report (Chapter 3).

## 4. How to Run

### Option A: Google Colab (Recommended, No Installation)

1. Go to https://colab.research.google.com and sign in with a Google account.
2. Choose **File → Upload notebook** and upload `run_in_colab.ipynb`.
3. Run the cells from top to bottom (**Runtime → Run all**). When asked, upload the repository ZIP file.
4. The full run takes about 3–5 minutes.

### Option B: Local Computer (Python 3.10+)

```bash
pip install -r requirements.txt
python src/pipeline.py          # forecasts → outputs/forecasts.csv (about 3 minutes)
python tests/run_checks.py      # verification checks
python src/evaluate.py          # accuracy tables → outputs/metrics_*.csv
python src/figures.py           # figures → outputs/figures/
```

## 5. Verification and Testing

`tests/run_checks.py` runs ten checks. All ten passed for the submitted results:

| Area | Checks |
|------|--------|
| **Data validation** | Both series complete, with no missing values, duplicates or gaps; 298-month common sample; regressor and features complete |
| **Leakage** | At tested origins and all horizons, no training target extends beyond the forecast origin |
| **Output integrity** | 413 forecasts per model (140 / 138 / 135 by horizon); no missing forecasts; every target after its origin |

The pipeline also stops with an error if the data or leakage checks fail during a run. The naive forecast acts as a sanity check on model output.

## 6. Results Summary

**Root Mean Squared Error (percentage points), January 2015 – August 2026. Lower is better.**

| Model | 1 Month | 3 Months | 6 Months |
|-------|---------|----------|----------|
| Naive | 0.111 | 0.233 | 0.365 |
| ARIMA | 0.109 | 0.235 | 0.376 |
| ARIMAX | 0.109 | 0.239 | 0.380 |
| Random Forest | 0.102 | 0.189 | 0.278 |
| XGBoost | 0.102 | 0.197 | 0.355 |

**Random Forest was the most accurate model overall**, mainly because of its performance during the COVID-19 shock. Outside 2020–2021 its advantage over ARIMA was 4–6%. See the main report (Chapters 4 and 5) for the full results and discussion.

## 7. Reproducibility Notes

- A fixed random seed (42) is used for all ML models.
- Package versions used are listed in `requirements.txt` (Python 3.12). Different versions may produce very small numerical differences.
- The selected ARIMA order and tuned ML settings are saved in `outputs/config.json`.

## 8. Limitations

The evaluation uses revised rather than real-time data, covers a single national series, and does not apply formal significance tests to differences in accuracy. The COVID-19 period contains only 24 forecasts per horizon. See the main report (Section 3.9 and Chapter 5).

## Citation

If you use this repository, please cite:

```
@article{unemployment-forecasting-2026,
  title={Forecasting UK Unemployment: Classical vs Machine Learning Approaches},
  author={[Your Name]},
  year={2026}
}
```

## Licence

This repository is licensed under the MIT Licence. See `LICENSE` for details.

---

For questions or issues, please open an issue on GitHub or contact the repository maintainer.
