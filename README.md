# Mutual Fund Analysis – Python + Streamlit Dashboard

Finds the top 30 high-return, low-risk mutual fund schemes out of 2,500+.

**Pipeline:** clean data -> descriptive stats -> MinMax normalisation -> weighted score -> Top 30 (Excel) -> dashboard.

**Score (0-100):** 35% 3Y return, 20% low expense ratio, 20% low std-dev (risk), 15% Sharpe, 10% moderate fund age (~8 yrs). Funds with 1Y return <= 0 are excluded.

## Run
```bash
pip install -r requirements.txt
python generate_sample_data.py      # SYNTHETIC data; skip if you have the real CSV
python analysis.py                  # or: python analysis.py path/to/real.csv
streamlit run app.py                # interactive dashboard
```
## Using real data
Download "Mutual Funds India" from Kaggle, save as `data/mutual_funds.csv`. It uses the same column names
(scheme_name, expense_ratio, returns_3yr, sd, sharpe, fund_age_yr, risk_level, rating, category, sub_category, amc_name, fund_manager, fund_size_cr...).

## Outputs
`outputs/top_30_mutual_funds.xlsx`, `outputs/analysis_charts.png`
