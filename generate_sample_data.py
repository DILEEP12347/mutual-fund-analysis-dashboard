"""Creates a SYNTHETIC mutual fund dataset (2,500 schemes) with the same columns as the
public Kaggle 'Mutual Funds India' dataset. Replace data/mutual_funds.csv with the real
file to run the analysis on real data."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 2500
cats = {"Equity": ["Large Cap", "Mid Cap", "Small Cap", "Flexi Cap", "ELSS", "Sectoral"],
        "Hybrid": ["Aggressive Hybrid", "Balanced Advantage", "Arbitrage"],
        "Debt": ["Liquid", "Short Duration", "Corporate Bond", "Gilt"],
        "Solution Oriented": ["Retirement", "Children"],
        "Other": ["Index Fund", "FoF"]}
ret3 = {"Equity": 24, "Hybrid": 14, "Debt": 6.5, "Solution Oriented": 15, "Other": 16}
sdv = {"Equity": 15, "Hybrid": 9, "Debt": 2.5, "Solution Oriented": 10, "Other": 12}
amcs = ["SBI", "HDFC", "ICICI Prudential", "Axis", "Nippon India", "Kotak", "Aditya Birla",
        "Bank of India", "UTI", "DSP", "Mirae Asset", "Franklin Templeton", "Quant", "Tata", "Canara Robeco"]
mgrs = [f"Manager {i}" for i in range(1, 121)]
rows = []
for i in range(N):
    t = rng.choice(list(cats), p=[.5, .15, .2, .05, .1]); s = rng.choice(cats[t])
    sd = max(sdv[t] + rng.normal(0, sdv[t] * .2), .5)
    r3 = ret3[t] + rng.normal(0, ret3[t] * .35) + (sd - sdv[t]) * .3
    idx = s == "Index Fund"
    er = max(rng.normal(.3 if idx else (.9 if t == "Debt" else 1.6), .35), .05)
    rows.append(dict(scheme_name=f"{rng.choice(amcs)} {s} Fund {i}", min_sip=rng.choice([100, 500, 1000]),
        min_lumpsum=rng.choice([1000, 5000, 10000]) , expense_ratio=round(er, 2),
        fund_size_cr=round(rng.lognormal(6.5, 1.3), 1), fund_age_yr=int(rng.integers(1, 21)),
        fund_manager=rng.choice(mgrs), sortino=round(rng.normal(1.2, .6), 2), alpha=round(rng.normal(1, 3), 2),
        sd=round(sd, 2), beta=round(rng.normal(.9, .25), 2), sharpe=round(rng.normal(.9, .5), 2),
        risk_level=int(np.clip(round(sd / 3.2) + 1, 1, 6)), amc_name=rng.choice(amcs) + " Mutual Fund",
        rating=int(rng.choice([0, 1, 2, 3, 4, 5], p=[.1, .1, .2, .3, .2, .1])), category=t, sub_category=s,
        returns_1yr=round(r3 * .6 + rng.normal(0, 8), 2), returns_3yr=round(r3, 2),
        returns_5yr=round(r3 * .9 + rng.normal(0, 3), 2)))
df = pd.DataFrame(rows)
df.loc[rng.choice(N, 60, replace=False), "returns_3yr"] = np.nan   # messy on purpose
df.loc[rng.choice(N, 40, replace=False), "rating"] = np.nan
df.loc[rng.choice(N, 30, replace=False), "expense_ratio"] = np.nan
df.to_csv("data/mutual_funds.csv", index=False); print("saved", df.shape)
