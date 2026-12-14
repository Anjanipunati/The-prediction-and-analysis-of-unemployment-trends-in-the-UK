# Installation and Setup Guide

## 📋 System Requirements

- **Python:** 3.10 or later (tested with 3.12)
- **OS:** Windows, macOS, or Linux
- **RAM:** Minimum 2GB (4GB recommended)
- **Disk Space:** 100MB for installation and data

## 🚀 Installation Methods

### Method 1: Google Colab (Recommended - No Installation)

**Advantages:**
- ✅ No installation required
- ✅ Runs in cloud (free, no local resources needed)
- ✅ All dependencies pre-installed
- ✅ Fast execution (3-5 minutes)

**Steps:**
1. Go to https://colab.research.google.com
2. Click "File" → "Upload notebook"
3. Select `run_in_colab.ipynb` from this project
4. Run all cells (Runtime → Run all)
5. When prompted, upload the ZIP file or navigate to data folder
6. Results display in notebook

**Result:** Complete output with all visualizations in browser

---

### Method 2: Local Installation (Windows/macOS/Linux)

#### Step 1: Install Python
Download from https://www.python.org/downloads/ (version 3.10+)

**Verify installation:**
```bash
python --version
pip --version
```

#### Step 2: Navigate to Project Directory
```bash
cd /path/to/uk-unemployment-forecasting
```

#### Step 3: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it:
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

#### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected packages:**
```
numpy==2.5.4
pandas==3.0.6
statsmodels==0.15.0
scikit-learn==1.9.1
xgboost==3.4.1
matplotlib==3.11.2
```

**Verify installation:**
```bash
pip list
```

#### Step 5: Run the Pipeline
```bash
# Main forecasting pipeline (creates forecasts)
python src/pipeline.py

# Run verification checks (confirms all is correct)
python tests/run_checks.py

# Calculate accuracy metrics
python src/evaluate.py

# Generate visualizations
python src/figures.py
```

**Expected runtime:** 3-5 minutes

**Output location:** `outputs/` directory

---

### Method 3: Using Conda (Alternative)

```bash
# Create conda environment
conda create -n unemployment-forecast python=3.12

# Activate environment
conda activate unemployment-forecast

# Install from requirements
pip install -r requirements.txt

# Run pipeline
python src/pipeline.py
```

---

## 📂 Directory Structure After Setup

```
uk-unemployment-forecasting/
├── data/
│   ├── MGSX.csv              ← Unemployment data (input)
│   └── AP2Y.csv              ← Vacancies data (input)
│
├── src/
│   ├── pipeline.py           ← Main script
│   ├── evaluate.py           ← Metrics calculation
│   └── figures.py            ← Visualization
│
├── tests/
│   └── run_checks.py         ← Verification suite
│
├── outputs/                  ← Generated after running
│   ├── forecasts.csv         ← 413 test forecasts
│   ├── metrics_overall.csv   ← Overall accuracy
│   ├── metrics_by_period.csv ← By-period accuracy
│   └── config.json           ← Model settings
│
├── README.md
├── PROJECT_SUMMARY.md
├── requirements.txt
└── INSTALLATION.md
```

---

## 🔧 Troubleshooting

### Issue: "Python not found"
**Solution:**
- Verify Python installation: `python --version`
- Try `python3` instead of `python`
- Add Python to PATH (Windows)

### Issue: "pip install fails"
**Solution:**
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

### Issue: "ModuleNotFoundError"
**Solution:**
- Verify virtual environment is activated
- Reinstall packages: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.10+)

### Issue: "No module named 'statsmodels'"
**Solution:**
```bash
pip install statsmodels
```

### Issue: Script runs but output is slow
**Solution:**
- This is normal (3-5 minutes is expected)
- Random Forest hyperparameter tuning is computationally intensive
- Use Google Colab for faster execution (cloud resources)

### Issue: "MGSX.csv not found"
**Solution:**
- Verify `data/` folder exists
- Check CSV files are in correct location
- Run from project root directory

---

## ✅ Verification

After installation, verify everything works:

```bash
# Check Python version
python --version

# Check all packages installed
pip list

# Run verification tests (should show 10 passed)
python tests/run_checks.py

# Check output files created
ls outputs/
```

**Expected output from run_checks.py:**
```
✓ Data validation: PASS
✓ Leakage detection: PASS
✓ Output integrity: PASS
... (10 total checks)
All tests passed!
```

---

## 🌐 Online Execution (No Local Installation)

### Google Colab
- Easiest option
- No installation needed
- Free GPU (optional)
- Results in browser

### Kaggle Notebooks
1. Upload to Kaggle
2. Create new notebook
3. Import dataset
4. Run cells

### Binder
1. Push to GitHub
2. Create Binder link
3. Run in browser

---

## 📊 Expected Results After Running

**Console output:**
- Data validation checks (all pass)
- ARIMA order selection results
- ML hyperparameter tuning progress
- Forecast generation status

**Generated files:**
- `outputs/forecasts.csv` - 413 forecasts
- `outputs/metrics_overall.csv` - Accuracy metrics
- `outputs/metrics_by_period.csv` - Period-specific metrics
- `outputs/config.json` - Configuration saved

**Execution time:** 180-300 seconds (3-5 minutes)

---

## 🆘 Still Having Issues?

1. **Check README.md** - Comprehensive documentation
2. **Review PROJECT_SUMMARY.md** - Project overview
3. **Run verification tests** - `python tests/run_checks.py`
4. **Check requirements.txt** - Exact versions needed
5. **Use Google Colab** - Easiest alternative

---

## 💡 Tips

✅ **Best Practice:**
- Use virtual environment (keeps dependencies isolated)
- Verify installation with `python tests/run_checks.py`
- Start with Google Colab if unsure
- Run from project root directory

✅ **For Windows Users:**
- Use `python` not `py`
- Use backslashes in paths or use forward slashes
- Consider using Git Bash for Unix-like experience

✅ **For macOS Users:**
- Use `python3` if default Python is 2.x
- May need Xcode command line tools: `xcode-select --install`

✅ **For Linux Users:**
- System Python may be different version
- Use `python3` and `pip3` explicitly
- May need to install system dependencies: `sudo apt-get install python3-dev`

---

## 📚 Additional Resources

- **Python Documentation:** https://docs.python.org/
- **Pandas:** https://pandas.pydata.org/
- **Statsmodels:** https://www.statsmodels.org/
- **Scikit-learn:** https://scikit-learn.org/
- **XGBoost:** https://xgboost.readthedocs.io/

---

**Installation Status:** Ready to Submit ✅
