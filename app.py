"""Mutual Fund Dashboard (Streamlit).   Run:  streamlit run app.py"""
from pathlib import Path
import pandas as pd, plotly.express as px, streamlit as st
from analysis import load_clean, score

st.set_page_config(page_title="Mutual Fund Dashboard", page_icon="📊", layout="wide")
PAL = ["#4F46E5", "#06B6D4", "#10B981", "#F59E0B", "#EF4444", "#8B5CF6"]
st.markdown("""<style>
.block-container{padding-top:1.5rem}
.hero{background:linear-gradient(120deg,#4F46E5,#06B6D4);color:#fff;padding:26px 30px;border-radius:18px;margin-bottom:18px}
.hero h1{color:#fff;margin:0;font-size:2.1rem} .hero p{margin:6px 0 0;font-size:1.05rem;opacity:.95}
.kpi{background:rgba(128,128,128,.12);border-left:6px solid #4F46E5;border-radius:14px;padding:14px 18px}
.kpi .v{font-size:1.9rem;font-weight:700} .kpi .l{font-size:.9rem;opacity:.75}
.tip{background:rgba(79,70,229,.12);border-radius:12px;padding:12px 16px;margin:8px 0 14px}
</style>""", unsafe_allow_html=True)

@st.cache_data
def get_data():
    return score(load_clean(Path(__file__).parent / "data" / "mutual_funds.csv"))

df = get_data().copy()
BANDS = ["Low risk", "Medium risk", "High risk"]
df["risk_band"] = pd.cut(df.sd, [-1, 5, 12, 1000], labels=BANDS)

st.markdown('<div class="hero"><h1>📊 Mutual Fund Analysis Dashboard</h1>'
            '<p>Find funds with <b>high returns</b>, <b>low fees</b> and <b>low risk</b> — in simple charts.</p></div>',
            unsafe_allow_html=True)

# ---------- sidebar filters ----------
sb = st.sidebar
sb.header("🎛️ Filters"); sb.caption("Choose options — every chart updates.")
cats = sorted(df.category.unique())
cat = sb.multiselect("Fund type", cats, default=cats)
band = sb.multiselect("Risk level", BANDS, default=BANDS)
amc = sb.multiselect("Company (AMC)", sorted(df.amc_name.dropna().unique()))
d = df[df.category.isin(cat) & df.risk_band.isin(band)]
if amc: d = d[d.amc_name.isin(amc)]
if d.empty:
    st.warning("No funds match these filters. Please select more options on the left."); st.stop()

def kpi(col, label, value):
    col.markdown(f'<div class="kpi"><div class="v">{value}</div><div class="l">{label}</div></div>', unsafe_allow_html=True)

sub = d.groupby("sub_category").agg(fee=("expense_ratio", "mean"), n=("scheme_name", "count"))
sub = sub[sub.n >= 3].sort_values("fee")
t1, t2, t3, t4 = st.tabs(["🏠 Overview", "⚖️ Risk vs Return", "🏆 Top 30 Funds", "🔍 Compare Funds"])

# ---------- tab 1 ----------
with t1:
    c = st.columns(4)
    kpi(c[0], "Funds analysed", f"{len(d):,}")
    kpi(c[1], "Total money managed (₹ Cr)", f"{d.fund_size_cr.sum():,.0f}")
    kpi(c[2], "Average 3-year return", f"{d.returns_3yr.mean():.1f}%")
    kpi(c[3], "Average yearly fee", f"{d.expense_ratio.mean():.2f}%")
    st.markdown('<div class="tip">💡 <b>How to read:</b> a mutual fund pools many people\'s money and invests it. '
                'We prefer funds that <b>earn more</b> (return), <b>charge less</b> (fee) and <b>swing less</b> (risk).</div>',
                unsafe_allow_html=True)
    l, r = st.columns(2)
    l.plotly_chart(px.pie(d.groupby("category", as_index=False).fund_size_cr.sum(), names="category",
                          values="fund_size_cr", hole=.55, title="Where is the money invested?",
                          color_discrete_sequence=PAL), use_container_width=True)
    bar = d.groupby("category", as_index=False).returns_3yr.mean().sort_values("returns_3yr")
    r.plotly_chart(px.bar(bar, x="returns_3yr", y="category", orientation="h", text_auto=".1f",
                          title="Average 3-year profit by fund type (%)", color_discrete_sequence=[PAL[0]],
                          labels={"returns_3yr": "3-year return (%)", "category": ""}), use_container_width=True)
    st.subheader("🧠 Key insights")
    top, top30, best = d.iloc[0], d.head(30), bar.iloc[-1]
    pts = [f"**{best.category}** funds earned the most on average: **{best.returns_3yr:.1f}%** over 3 years.",
           f"Best overall fund in your selection: **{top.scheme_name}** (score {top.score:.0f}/100).",
           f"The Top 30 funds have an average risk of **{top30.sd.mean():.1f}**, compared with {d.sd.mean():.1f} for all funds."]
    if len(sub) > 1:
        pts.insert(1, f"Cheapest fund group: **{sub.index[0]}** ({sub.fee.iloc[0]:.2f}% fee). "
                      f"Costliest: **{sub.index[-1]}** ({sub.fee.iloc[-1]:.2f}%).")
    st.markdown("\n".join(f"- {p}" for p in pts))
    st.caption("Educational project based on past data. Past returns do not guarantee future returns — not financial advice.")

# ---------- tab 2 ----------
with t2:
    st.markdown('<div class="tip">💡 <b>How to read:</b> each dot is one fund. <b>Higher</b> = more profit. '
                '<b>Further right</b> = riskier (bumpier ride). The best funds sit <b>high and to the left</b>.</div>',
                unsafe_allow_html=True)
    st.plotly_chart(px.scatter(d, x="sd", y="returns_3yr", color="category", hover_name="scheme_name",
                               opacity=.75, color_discrete_sequence=PAL,
                               labels={"sd": "Risk (higher = bumpier)", "returns_3yr": "3-year return (%)"},
                               title="Risk vs 3-year return"), use_container_width=True)
    if len(sub) > 1:
        k = min(8, len(sub))
        l, r = st.columns(2)
        l.plotly_chart(px.bar(sub.head(k).reset_index(), x="fee", y="sub_category", orientation="h",
                              title=f"💚 {k} cheapest fund groups (fee %)", color_discrete_sequence=[PAL[2]],
                              labels={"fee": "Average fee (%)", "sub_category": ""}), use_container_width=True)
        r.plotly_chart(px.bar(sub.tail(k).reset_index(), x="fee", y="sub_category", orientation="h",
                              title=f"🔴 {k} costliest fund groups (fee %)", color_discrete_sequence=[PAL[4]],
                              labels={"fee": "Average fee (%)", "sub_category": ""}), use_container_width=True)

# ---------- tab 3 ----------
with t3:
    st.markdown('<div class="tip">💡 Funds are ranked by a <b>score out of 100</b> that rewards high 3-year return, '
                'low fee, low risk, good Sharpe ratio and a moderate fund age.</div>', unsafe_allow_html=True)
    names = {"scheme_name": "Fund", "category": "Type", "returns_1yr": "1Y return %", "returns_3yr": "3Y return %",
             "expense_ratio": "Fee %", "sd": "Risk", "sharpe": "Sharpe", "score": "Score (0-100)"}
    show = d.head(30)[list(names)].rename(columns=names).round(2)
    show.insert(0, "Rank", range(1, len(show) + 1))
    st.dataframe(show, hide_index=True, use_container_width=True,
                 column_config={"Score (0-100)": st.column_config.ProgressColumn("Score (0-100)", min_value=0,
                                                                                  max_value=100, format="%.0f")})
    st.download_button("⬇️ Download this Top 30 (CSV)", show.to_csv(index=False).encode(), "top_30_funds.csv", "text/csv")
    with st.expander("How is the score calculated?"):
        st.write("Each fund is compared with other funds of its own type (Equity, Debt, Hybrid…). "
                 "Weights: 3-year return 30%, risk 25%, fee 20%, Sharpe ratio 15%, fund age 10%. "
                 "Funds with a negative 1-year return and obvious data errors are removed.")

# ---------- tab 4 ----------
with t4:
    opts = d.scheme_name.tolist()
    pick = st.multiselect("Pick 2 to 4 funds to compare", opts, default=opts[:3], max_selections=4)
    if len(pick) < 2:
        st.info("Select at least 2 funds.")
    else:
        cmp = d[d.scheme_name.isin(pick)]
        long = cmp.melt(id_vars="scheme_name", value_vars=["returns_1yr", "returns_3yr", "returns_5yr"],
                        var_name="Period", value_name="Return %")
        long["Period"] = long.Period.map({"returns_1yr": "1 year", "returns_3yr": "3 years", "returns_5yr": "5 years"})
        st.plotly_chart(px.bar(long, x="scheme_name", y="Return %", color="Period", barmode="group",
                               color_discrete_sequence=PAL, labels={"scheme_name": ""}, title="Returns compared"),
                        use_container_width=True)
        st.dataframe(cmp[["scheme_name", "category", "expense_ratio", "sd", "sharpe", "fund_size_cr", "score"]].round(2),
                     hide_index=True, use_container_width=True)
