"""Mutual fund analysis: clean -> describe -> normalize -> score -> Top 30 -> Excel + charts."""
import sys, pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

SRC = sys.argv[1] if len(sys.argv) > 1 else "data/mutual_funds.csv"
NUM = ["min_sip", "min_lumpsum", "expense_ratio", "fund_size_cr", "fund_age_yr", "sortino", "alpha",
       "sd", "beta", "sharpe", "risk_level", "rating", "returns_1yr", "returns_3yr", "returns_5yr"]

def load_clean(path=SRC):
    df = pd.read_csv(path).drop_duplicates()
    df.columns = df.columns.str.strip().str.lower()
    for c in NUM:                                    # standardise numeric formats ("12.5%" -> 12.5)
        df[c] = pd.to_numeric(df[c].astype(str).str.replace(r"[%₹,]", "", regex=True), errors="coerce")
    df = df.dropna(subset=["returns_3yr", "expense_ratio"])        # core metrics must exist
    df["rating"] = df["rating"].fillna(0)
    for c in ["sd", "sharpe", "returns_1yr", "returns_5yr"]:       # fill the rest with median
        df[c] = df[c].fillna(df[c].median())
    return df.reset_index(drop=True)

def score(df):
    d = df.copy()
    # 1) drop obvious data errors seen in the real file (e.g. sd ~78, Debt funds with 30%+ returns)
    d = d[d["sd"] < 40]
    d = d[~((d["category"] == "Debt") & (d["returns_3yr"] > 15))]
    # 2) winsorise (clip 2%-98%) so a few extreme values don't squash the scaled range
    for c in ["returns_3yr", "expense_ratio", "sd", "sharpe"]:
        lo, hi = d[c].quantile([.02, .98]); d[c + "_w"] = d[c].clip(lo, hi)
    d["age_fit"] = -(d["fund_age_yr"] - 8).abs()      # "moderate age": closest to 8 yrs is best
    # 3) In this data return and risk rise together, so a global score always favours small-cap equity.
    #    Instead rank every fund against its OWN category peers (percentile 0-1) -> "best in class".
    cols = ["returns_3yr_w", "expense_ratio_w", "sd_w", "age_fit", "sharpe_w"]
    p = d.groupby("category")[cols].rank(pct=True)
    d["score"] = (0.30 * p.returns_3yr_w + 0.20 * (1 - p.expense_ratio_w) + 0.25 * (1 - p.sd_w)
                  + 0.10 * p.age_fit + 0.15 * p.sharpe_w) * 100
    d = d[d["returns_1yr"] > 0]                       # consistency filter
    return d.sort_values("score", ascending=False)

def export_top30(top, path="outputs/top_30_mutual_funds.xlsx"):
    keep = ["scheme_name", "amc_name", "category", "sub_category", "returns_1yr", "returns_3yr",
            "expense_ratio", "sd", "sharpe", "fund_age_yr", "risk_level", "rating", "fund_size_cr", "score"]
    out = top[keep].head(30).round(2).reset_index(drop=True); out.insert(0, "rank", out.index + 1)
    with pd.ExcelWriter(path, engine="openpyxl") as w:
        out.to_excel(w, sheet_name="Top 30", index=False)
        from openpyxl.styles import Font, PatternFill
        ws = w.sheets["Top 30"]
        for c in ws[1]: c.font = Font(name="Arial", bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F4E78")
        for col in ws.columns: ws.column_dimensions[col[0].column_letter].width = 26 if col[0].column == 2 else 15
        ws.freeze_panes = "A2"
    return out

if __name__ == "__main__":
    df = load_clean(); print("Clean rows:", len(df)); print(df[NUM].describe().round(2).T[["mean", "50%", "min", "max", "std"]])
    top = score(df); t30 = export_top30(top); print("\nTop 10:\n", t30[["rank", "scheme_name", "returns_3yr", "expense_ratio", "sd", "score"]].head(10).to_string(index=False))
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))
    df.groupby("category").returns_3yr.mean().sort_values().plot.barh(ax=ax[0, 0], title="Avg 3Y return by category (%)")
    df.groupby("sub_category").expense_ratio.mean().sort_values().plot.barh(ax=ax[0, 1], title="Avg expense ratio by sub-category (%)", color="tab:orange")
    ax[1, 0].scatter(df.sd, df.returns_3yr, s=6, alpha=.3); ax[1, 0].scatter(t30.sd, t30.returns_3yr, s=30, c="red", label="Top 30")
    ax[1, 0].set(title="Risk vs 3Y return", xlabel="Std dev", ylabel="3Y return %"); ax[1, 0].legend()
    df.groupby("amc_name").returns_3yr.mean().nlargest(10).sort_values().plot.barh(ax=ax[1, 1], title="Top 10 AMCs by avg 3Y return", color="tab:green")
    plt.tight_layout(); plt.savefig("outputs/analysis_charts.png", dpi=110); print("\nSaved Excel + charts to outputs/")
