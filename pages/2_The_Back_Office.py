import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# PAGE STYLE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #FAF8F2;
    color: #343B35;
}
h1, h2, h3, h4 {
    color: #344D3B !important;
}
p, label, .stMarkdown, .stCaption {
    color: #465247;
}
section[data-testid="stSidebar"] {
    background-color: #E5EDE1;
}
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DEDCCF;
    border-radius: 14px;
    padding: 16px;
}
div[data-testid="stMetricLabel"] {
    color: #526052 !important;
}
div[data-testid="stMetricValue"] {
    color: #344D3B !important;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #DEDCCF;
    border-radius: 10px;
}
hr {
    border-color: #D8D3C5;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #E5EDE1, #F5EBDD);
    padding: 28px;
    border-radius: 18px;
    margin-bottom: 18px;
">
    <div style="color:#526052;font-size:13px;font-weight:700;letter-spacing:1px;">
        THE RETAIL STOCK SHOP · HISTORICAL RESEARCH
    </div>
    <h1 style="color:#344D3B;font-size:36px;margin:6px 0;">
        🗂️ The Back Office
    </h1>
    <p style="color:#526052;font-size:16px;margin:0;">
        See what our strategies selected — and what happened next.
    </p>
</div>
""", unsafe_allow_html=True)

st.info(
    "**Pilot project:** This is a small exploratory example using six companies and "
    "one historical snapshot. It demonstrates the comparison process; it is not a "
    "validated backtest, investment recommendation, or evidence of predictive power."
)


# ==========================================
# LOAD THE RESEARCH RESULTS
# ==========================================

@st.cache_data
def load_results():
    current = pd.read_csv("research/PILOT_2025_FULL_FACTOR_RESULTS.csv")
    operating = pd.read_csv("research/PILOT_2025_EBIT_MAPPING_SENSITIVITY_RESULTS.csv")
    selections = pd.read_csv("research/PILOT_2025_CATEGORY_STRATEGY_COMPARISON.csv")

    for frame in (current, operating):
        numeric_columns = [
            "risk_score", "valuation_score", "quality_score", "overall_score",
            "forward_return_pct"
        ]
        for column in numeric_columns:
            frame[column] = pd.to_numeric(frame[column], errors="coerce")
        frame["ticker"] = frame["ticker"].astype(str).str.upper().str.strip()

    selections["strategy"] = selections["strategy"].astype(str)
    selections["ticker"] = selections["ticker"].astype(str).str.upper().str.strip()
    selections["selection_rank"] = pd.to_numeric(
        selections["selection_rank"], errors="coerce"
    )
    selections["forward_return_pct"] = pd.to_numeric(
        selections["forward_return_pct"], errors="coerce"
    )
    selections["strategy_portfolio_return_pct"] = pd.to_numeric(
        selections["strategy_portfolio_return_pct"], errors="coerce"
    )
    selections["spy_return_pct"] = pd.to_numeric(
        selections["spy_return_pct"], errors="coerce"
    )
    return current, operating, selections


try:
    current_results, operating_results, selections = load_results()
except Exception as error:
    st.error("The historical pilot files could not be loaded.")
    st.caption(
        "The Back Office reads its checked-in research CSV files from the research folder."
    )
    st.exception(error)
    st.stop()


# ==========================================
# SCENARIO AND STRATEGY CONTROLS
# ==========================================

scenario_label = st.selectbox(
    "EBIT calculation used for the pilot",
    [
        "Original pilot proxy",
        "Consistent operating-income sensitivity"
    ],
    help=(
        "The original app reads Yahoo's annual EBIT field. Its exact historical "
        "provider response is unavailable, so the second option tests a consistent "
        "filing-reported operating-income alternative."
    )
)

if scenario_label == "Consistent operating-income sensitivity":
    results = operating_results.copy()
    scenario_note = (
        "Uses filing-reported operating income as a consistent EBIT candidate for "
        "Earnings Yield, ROC and Altman Z. This is a sensitivity scenario, not proof "
        "of the exact historical Yahoo EBIT values."
    )
else:
    results = current_results.copy()
    scenario_note = (
        "Uses the original pilot's filing-derived EBIT proxies. EBIT construction "
        "was not fully consistent across all six companies."
    )

strategy_options = ["Risk", "Valuation", "Quality", "Overall"]
selected_strategy = st.selectbox(
    "Explore a strategy",
    strategy_options,
    index=3
)

snapshot_date = str(results["snapshot_date"].iloc[0])
end_date = str(results["return_end_date"].iloc[0]) if "return_end_date" in results else "2026-07-01"
spy_return = float(selections["spy_return_pct"].dropna().iloc[0])


# ==========================================
# SUMMARY
# ==========================================

strategy_returns = (
    selections.groupby("strategy", as_index=False)
    .agg(strategy_return=("strategy_portfolio_return_pct", "first"))
)
strategy_returns["strategy"] = pd.Categorical(
    strategy_returns["strategy"], categories=strategy_options, ordered=True
)
strategy_returns = strategy_returns.sort_values("strategy")
best_row = strategy_returns.loc[strategy_returns["strategy_return"].idxmax()]

metric_one, metric_two, metric_three, metric_four = st.columns(4)
with metric_one:
    st.metric("Companies tested", f"{results['ticker'].nunique()}")
with metric_two:
    st.metric("Snapshot date", snapshot_date)
with metric_three:
    st.metric("Best pilot strategy", str(best_row["strategy"]))
    st.caption(f"{best_row['strategy_return']:+.2f}% return")
with metric_four:
    st.metric("SPY benchmark", f"{spy_return:+.2f}%")

st.divider()


# ==========================================
# STRATEGY COMPARISON
# ==========================================

st.subheader("📊 How did the strategies perform?")
st.caption(
    "Each strategy selects its three highest-scoring companies at the snapshot date. "
    "The three positions are equally weighted and held through the end of the test."
)

chart_data = strategy_returns.copy()
chart_data["strategy"] = chart_data["strategy"].astype(str)
chart_data = pd.concat(
    [
        chart_data,
        pd.DataFrame([{"strategy": "SPY benchmark", "strategy_return": spy_return}])
    ],
    ignore_index=True
)
chart = px.bar(
    chart_data,
    x="strategy",
    y="strategy_return",
    text="strategy_return"
)
chart.update_traces(
    texttemplate="%{text:+.2f}%",
    textposition="outside",
    marker_color="#789477",
    cliponaxis=False
)
chart.update_layout(
    paper_bgcolor="#FAF8F2",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#465247"),
    xaxis_title="",
    yaxis_title="Total return",
    yaxis_ticksuffix="%",
    showlegend=False,
    margin=dict(l=10, r=10, t=25, b=10)
)
chart.update_yaxes(gridcolor="#E8E5DC", zeroline=True, zerolinecolor="#B9B7AC")
chart.update_xaxes(showgrid=False)
st.plotly_chart(chart, use_container_width=True)

comparison_table = chart_data.rename(
    columns={"strategy": "Strategy", "strategy_return": "One-year return"}
).copy()
comparison_table["One-year return"] = comparison_table["One-year return"].map(
    lambda value: f"{value:+.2f}%"
)
st.dataframe(comparison_table, hide_index=True, use_container_width=True)

st.divider()


# ==========================================
# SELECTED STRATEGY BREAKDOWN
# ==========================================

st.subheader(f"🧾 {selected_strategy}: what did it pick?")
strategy_rows = selections[
    selections["strategy"] == selected_strategy
].sort_values("selection_rank").copy()

selected_tickers = strategy_rows["ticker"].tolist()
selected_return = float(
    strategy_rows["strategy_portfolio_return_pct"].dropna().iloc[0]
)
difference = selected_return - spy_return

left, right = st.columns([2, 1])
with left:
    st.markdown("**The three companies selected on the snapshot date**")
    company_rows = strategy_rows.merge(
        results[["ticker", "forward_return_pct"]],
        on="ticker",
        how="left",
        suffixes=("_selection", "_result")
    )
    company_rows["Actual one-year return"] = company_rows[
        "forward_return_pct_result"
    ].map(lambda value: f"{value:+.2f}%")
    company_rows = company_rows.rename(
        columns={"selection_rank": "Selection rank", "ticker": "Ticker"}
    )
    st.dataframe(
        company_rows[["Selection rank", "Ticker", "Actual one-year return"]],
        hide_index=True,
        use_container_width=True
    )
with right:
    st.metric("Equal-weight portfolio", f"{selected_return:+.2f}%")
    st.metric("Difference vs. SPY", f"{difference:+.2f} pp")

st.markdown("**How did all six companies perform?**")
factor_column = {
    "Risk": "risk_score",
    "Valuation": "valuation_score",
    "Quality": "quality_score",
    "Overall": "overall_score"
}[selected_strategy]
ranked = results.sort_values(
    [factor_column, "ticker"],
    ascending=[False, True]
).copy()
ranked.insert(0, "Strategy rank", range(1, len(ranked) + 1))
ranked["Selected"] = ranked["ticker"].isin(selected_tickers).map(
    {True: "Selected", False: "Not selected"}
)
ranked["Score"] = ranked[factor_column].map(
    lambda value: f"{value:.2f}" if pd.notna(value) else "—"
)
ranked["Actual return"] = ranked["forward_return_pct"].map(
    lambda value: f"{value:+.2f}%" if pd.notna(value) else "—"
)
st.dataframe(
    ranked[["Strategy rank", "ticker", "Score", "Selected", "Actual return"]].rename(
        columns={"ticker": "Ticker"}
    ),
    hide_index=True,
    use_container_width=True
)

st.divider()


# ==========================================
# METHODOLOGY AND LIMITATIONS
# ==========================================

with st.expander("How this pilot works"):
    st.markdown(
        f"""
        - **Snapshot:** {snapshot_date}. Only financial information available by the
          snapshot date is intended to contribute to the starting scores.
        - **Holding period:** approximately one year, ending {end_date}.
        - **Selection rule:** the three highest-scoring companies in each strategy.
        - **Weighting:** one-third in each selected company.
        - **Return convention:** adjusted-price returns, incorporating splits and
          dividend adjustments; dividends are not added a second time.
        - **Benchmark:** SPY over the same period.
        - **EBIT scenario:** {scenario_note}
        """
    )

with st.expander("Important limitations"):
    st.markdown(
        """
        - Only six companies from the current app universe are included, creating
          survivorship/current-universe bias.
        - Percentile scores are relative to these six pilot companies, not the full
          retail peer universe used by the live Store.
        - Some financial inputs are filing-based reconstructions or proxies; exact
          historical Yahoo field parity has not been established.
        - This is one snapshot and one holding period. It cannot show consistency
          across market environments, rolling performance, or drawdowns.
        - Transaction costs, slippage and taxes are excluded.
        - The top-three equal-weight rule is a demonstration choice, not an optimized
          portfolio or investment recommendation.
        - Six observations are far too few to establish predictive power or
          statistical significance.
        """
    )

st.caption(
    "The Retail Stock Shop · The Back Office | Exploratory historical research only"
)
