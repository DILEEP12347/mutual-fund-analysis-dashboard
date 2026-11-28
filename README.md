# 📊 Mutual Fund Analysis Dashboard

An interactive **Python + Streamlit** dashboard that analyses **790+ Indian mutual funds** and ranks the **Top 30** by return, fee and risk, so an investor can shortlist funds quickly using data instead of guesswork.

🔗 **Live demo:** [dileep-mutual-fund-dashboard.streamlit.app](https://dileep-mutual-fund-dashboard.streamlit.app/)

## 🎯 Problem
There are hundreds of mutual funds, and it is hard to tell which ones give **good returns, at a low cost, without too much risk**. This project cleans real fund data, scores every fund and shows the results in simple, interactive charts.

## 🖼️ Dashboard Preview
| | |
|---|---|
| ![Dashboard 1](screenshots/Screenshot%202026-11-28%20163641.png) | ![Dashboard 2](screenshots/Screenshot%202026-11-28%20163852.png) |
| ![Dashboard 3](screenshots/Screenshot%202026-11-28%20163948.png) | ![Dashboard 4](screenshots/Screenshot%202026-11-28%20164013.png) |
| ![Dashboard 5](screenshots/Screenshot%202026-11-28%20164102.png) | ![Dashboard 6](screenshots/Screenshot%202026-11-28%20164231.png) |

## ✨ Features
- **Overview:** key numbers (funds analysed, total money managed, average 3-year return, average fee) and where the money is invested
- **Risk vs Return:** every fund as a dot, plus the cheapest and costliest fund groups
- **Top 30 Funds:** score-ranked table with a CSV download button
- **Compare Funds:** pick 2–4 funds and compare their 1, 3 and 5-year returns side by side
- **Filters:** fund type, risk level (low / medium / high) and company (AMC)

## 🧠 How It Works
1. **Clean** the data: remove duplicates, fix number formats, handle missing values
2. **Remove data errors** (for example impossible risk values) and clip extreme values
3. **Score** each fund out of 100, compared with funds of its own category:

| Factor | Weight |
|---|---|
| 3-year return (higher is better) | 30% |
| Risk / standard deviation (lower is better) | 25% |
| Expense ratio / fee (lower is better) | 20% |
| Sharpe ratio (higher is better) | 15% |
| Fund age (moderate is best) | 10% |

4. **Rank** funds with a positive 1-year return and export the **Top 30** to Excel
5. **Visualise** everything in a Streamlit dashboard

## 🔎 Sample Results (Top 10)
| Rank | Fund | 3Y Return % | Fee % | Risk | Score |
|---|---|---|---|---|---|
| 1 | AXIS Small Cap Fund | 34.5 | 0.54 | 14.71 | 87.6 |
| 2 | ICICI Pru Dividend Yield Equity Fund | 37.6 | 0.66 | 15.42 | 84.5 |
| 3 | ICICI Pru Passive Strategy Fund | 26.3 | 0.06 | 14.83 | 80.2 |
| 4 | Motilal Oswal Midcap Fund | 34.0 | 0.87 | 15.34 | 79.5 |
| 5 | Parag Parikh Flexi Cap Fund | 33.6 | 0.75 | 14.53 | 78.4 |
| 6 | Navi Large Cap Equity Fund | 32.6 | 0.31 | 15.37 | 77.0 |
| 7 | Kotak Multi Asset Allocator FoF – Dynamic | 25.0 | 0.13 | 10.99 | 76.5 |
| 8 | Navi Large & Midcap Fund | 28.7 | 0.35 | 15.37 | 75.5 |
| 9 | Templeton India Equity Income Fund | 37.7 | 1.30 | 13.41 | 75.4 |
| 10 | PGIM India Midcap Opportunities Fund | 42.9 | 0.46 | 18.52 | 75.2 |

## 💡 Key Insights
- Across 793 cleaned funds, the **average 3-year return is about 18.5%** and the **average fee is about 0.72%**.
- **Higher return usually comes with higher risk**: in the Risk vs Return chart, funds rise from the low-risk, low-return corner (debt) to the high-risk, high-return corner (equity).
- Equity funds (small cap, midcap, flexi cap, dividend yield) dominate the top of the ranking, but **low-cost funds such as ICICI Pru Passive Strategy (0.06% fee)** also score well.
- Fees differ a lot between fund groups, so choosing a low-cost fund can add to long-term returns.

## 🛠️ Tech Stack
Python · Pandas · NumPy · Scikit-learn · Plotly · Streamlit · OpenPyXL

## ▶️ How to Run
```bash
git clone https://github.com/DILEEP12347/mutual-fund-analysis-dashboard.git
cd mutual-fund-analysis-dashboard
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python analysis.py             # cleans data, scores funds, saves Top 30 Excel + charts
streamlit run app.py           # opens the dashboard at localhost:8501
```

## 📁 Project Structure
```
├── analysis.py              # cleaning, scoring, Top 30 export
├── app.py                   # Streamlit dashboard
├── generate_sample_data.py  # makes a synthetic dataset (for testing only)
├── data/mutual_funds.csv    # fund dataset
├── outputs/                 # Top 30 Excel file and charts
├── screenshots/             # dashboard screenshots
└── requirements.txt
```

## 📚 Data Source
*Mutual Funds India – Detailed* on Kaggle (by Ravi Burnawal).

## ⚠️ Disclaimer
This is an educational project based on past data. Past returns do not guarantee future returns. It is **not financial advice**.

## 👤 Author
**Dileep** · [GitHub](https://github.com/DILEEP12347)
