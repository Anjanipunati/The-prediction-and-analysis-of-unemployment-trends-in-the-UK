# UK Unemployment Forecasting: Project Summary

## 🎯 Project Overview

This project compares classical and machine learning approaches for forecasting UK unemployment rates using 25 years of Office for National Statistics (ONS) data. The analysis employs expanding-window rolling-origin evaluation to generate 413 test forecasts across five different models.

## 📈 Methodology

### Models Evaluated
1. **Naive** - No-change forecast (baseline reference)
2. **ARIMA(1,1,1)** - Classical time series model
3. **ARIMAX** - ARIMA with exogenous vacancies variable
4. **Random Forest** - Ensemble machine learning model
5. **XGBoost** - Gradient boosting machine learning model

### Key Features
- **Sample Period:** November 2001 – August 2026 (298 observations)
- **Forecast Horizons:** 1, 3, and 6 months ahead
- **Evaluation Method:** Expanding-window rolling origin (true time-series cross-validation)
- **Test Period:** December 2014 – August 2026 (140+ forecasts per horizon)
- **Features:** Lagged unemployment changes, current rate, vacancy growth

### Data Sources
- **Unemployment:** ONS MGSX series (Feb 1971 – Aug 2026)
- **Vacancies:** ONS AP2Y series (May 2001 – Sep 2026)
- **License:** Open Government Licence v3.0

## 📊 Key Results

**Root Mean Squared Error (percentage points) - Lower is Better:**

| Model | 1 Month | 3 Months | 6 Months | Average |
|-------|---------|----------|----------|---------|
| Naive | 0.111 | 0.233 | 0.365 | 0.236 |
| ARIMA | 0.109 | 0.235 | 0.376 | 0.240 |
| ARIMAX | 0.109 | 0.239 | 0.380 | 0.243 |
| Random Forest | **0.102** | **0.189** | **0.278** | **0.190** |
| XGBoost | 0.102 | 0.197 | 0.355 | 0.218 |

**Key Findings:**
- Random Forest achieved **21% lower error** than ARIMA on average
- Advantage most pronounced during COVID-19 shock (2020-21)
- Outside COVID period: 4-6% improvement over ARIMA
- XGBoost competitive at short horizons (1-3 months)

## 🗂️ Project Structure

```
uk-unemployment-forecasting/
├── README.md                          # Full documentation
├── PROJECT_SUMMARY.md                 # This file
├── INSTALLATION.md                    # Setup instructions
├── requirements.txt                   # Python dependencies
│
├── data/
│   ├── MGSX.csv                      # Unemployment rate (667 observations)
│   └── AP2Y.csv                      # UK vacancies (305 observations)
│
├── src/
│   ├── pipeline.py                   # Main forecasting pipeline
│   ├── evaluate.py                   # Accuracy metrics
│   └── figures.py                    # Visualization generation
│
├── tests/
│   └── run_checks.py                 # 10 automated verification tests
│
└── outputs/
    ├── forecasts.csv                 # 413 test forecasts
    ├── metrics_overall.csv           # Accuracy by horizon
    ├── metrics_by_period.csv         # Accuracy by COVID period
    └── config.json                   # Model configurations
```

## 🛠️ Technical Stack

- **Language:** Python 3.12
- **Data Processing:** Pandas, NumPy
- **Time Series:** Statsmodels (ARIMA)
- **Machine Learning:** Scikit-learn (Random Forest), XGBoost
- **Visualization:** Matplotlib
- **Cloud:** Google Colab compatible

## ✅ Quality Assurance

The project includes comprehensive verification:
- **10 automated tests** checking data, leakage, and output integrity
- **Data validation:** No missing values, duplicates, or gaps
- **Leakage detection:** No training target extends past forecast origin
- **Output verification:** 413 forecasts per model, all periods covered

All tests passed ✓

## 📂 File Descriptions

### Source Code
| File | Purpose | Lines |
|------|---------|-------|
| `pipeline.py` | Main pipeline with data loading, feature engineering, model training | 220+ |
| `evaluate.py` | RMSE/MAE calculation overall and by period | 40+ |
| `figures.py` | Generate publication-quality visualizations | 150+ |
| `run_checks.py` | Automated verification suite | 60+ |

### Data Files
| File | Coverage | Records | Source |
|------|----------|---------|--------|
| `MGSX.csv` | Feb 1971 – Aug 2026 | 667 | ONS |
| `AP2Y.csv` | May 2001 – Sep 2026 | 305 | ONS |

### Results Files
| File | Contains |
|------|----------|
| `forecasts.csv` | All 413 test forecasts with actual values |
| `metrics_overall.csv` | RMSE/MAE by horizon for all models |
| `metrics_by_period.csv` | Metrics split by Pre-COVID, COVID, Post-COVID |
| `config.json` | ARIMA order and tuned ML hyperparameters |

## 🚀 Quick Start

### Local Execution
```bash
pip install -r requirements.txt
python src/pipeline.py          # Run forecasting pipeline (3 min)
python tests/run_checks.py      # Verify data and outputs
python src/evaluate.py          # Calculate accuracy metrics
python src/figures.py           # Generate visualizations
```

### Google Colab (Recommended)
- Open Google Colab (https://colab.research.google.com)
- Upload `run_in_colab.ipynb`
- Run all cells (3-5 minutes total)
- No installation required

## 📝 Usage Instructions

### For Replication
1. Install Python 3.10+
2. Install dependencies: `pip install -r requirements.txt`
3. Place data files in `data/` directory
4. Run: `python src/pipeline.py`
5. Verify: `python tests/run_checks.py`

### For Further Research
- Modify hyperparameters in `src/pipeline.py`
- Add new features in feature engineering section
- Extend to other economic indicators
- Apply to different forecast horizons

## 🔍 Reproducibility

- **Fixed Random Seed:** 42 (for ML models)
- **Package Versions:** Listed in `requirements.txt`
- **Configuration Saved:** All settings in `outputs/config.json`
- **Data Vintage:** November 2026 release (documented in README)

## 📚 References

**Key Papers:**
- Box & Jenkins (1976) - ARIMA methodology
- Hyndman & Athanasopoulos (2021) - Forecasting principles
- Hastie, Tibshirani & Friedman (2009) - Statistical learning

**Data Source:**
- Office for National Statistics (ONS)
- UK Labour Market Release (November 2026)

## 👤 Author

Prepared for university submission as part of coursework on forecasting methods and machine learning applications to economic data.

## 📄 License

MIT License - See LICENSE file for details

## 📞 Support

For questions or issues:
1. Check README.md for detailed documentation
2. Review INSTALLATION.md for setup help
3. Run `python tests/run_checks.py` for diagnostics
4. See output logs for error details

---

**Project Status:** ✅ Complete and Ready for Submission

**Last Updated:** December 14, 2026
**Verification Status:** All 10 tests passed ✓
**Data Coverage:** Feb 1971 – Aug 2026
**Forecast Accuracy:** RMSE 0.102–0.278 (depending on horizon)
