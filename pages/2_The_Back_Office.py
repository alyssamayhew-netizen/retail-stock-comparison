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
    "**Two complementary research views:** The six-company pilot compares historical "
    "factor strategies; the broader sample reports realized one-year returns for 152 "
    "additional US stocks. Both are exploratory and subject to current-universe "
    "survivorship bias. The 152-stock panel is not factor-ranked."
)


# ==========================================
# LOAD HARMONIZED RESEARCH DATA
# ==========================================

SNAPSHOT_PERIODS = {
    "2022": {
        "snapshot_date": "2022-07-01",
        "price_start": "2022-07-01",
        "return_end": "2023-07-03",
        "note": "The one-year anniversary fell on a Saturday; the next trading session was July 3, 2023."
    },
    "2023": {
        "snapshot_date": "2023-07-01",
        "price_start": "2023-07-03",
        "return_end": "2024-07-01",
        "note": "July 1, 2023 was a Saturday; July 3, 2023 was the next trading session and price date."
    },
    "2024": {
        "snapshot_date": "2024-07-01",
        "price_start": "2024-07-01",
        "return_end": "2025-07-01",
        "note": "Both endpoints were trading sessions."
    },
    "2025": {
        "snapshot_date": "2025-07-01",
        "price_start": "2025-07-01",
        "return_end": "2026-07-01",
        "note": "Both endpoints were trading sessions."
    }
}

STRATEGY_OPTIONS = ["Risk", "Valuation", "Quality", "Overall"]
STRATEGY_SCORE_COLUMNS = {
    "Risk": "risk_score",
    "Valuation": "valuation_score",
    "Quality": "quality_score",
    "Overall": "overall_score"
}
COMPANY_LABELS = {
    "AZO": "AutoZone",
    "COST": "Costco",
    "HD": "Home Depot",
    "LOW": "Lowe's",
    "TGT": "Target",
    "WMT": "Walmart"
}


@st.cache_data
def load_results():
    factors = pd.read_csv("research/HARMONIZED_FACTOR_RESULTS.csv")
    strategies = pd.read_csv("research/HARMONIZED_STRATEGY_COMPARISON.csv")

    # The research export retains a duplicate copy of its percentile/score
    # columns for audit comparison. Use the first, canonical set.
    factors = factors.loc[:, ~factors.columns.duplicated()].copy()

    numeric_columns = [
        "nwc_to_assets", "sta", "snoa_debt_only", "cfoa",
        "altman_z_operating_income", "bm", "earnings_yield_operating_income",
        "roc_operating_income", "ms", "mg", "forward_return_pct",
        "risk_score", "valuation_score", "quality_score", "overall_score",
        "nwc_to_assets_percentile", "sta_percentile",
        "snoa_debt_only_percentile", "cfoa_percentile",
        "altman_z_operating_income_percentile", "bm_percentile",
        "earnings_yield_operating_income_percentile",
        "roc_operating_income_percentile", "ms_percentile", "mg_percentile"
    ]
    for column in numeric_columns:
        factors[column] = pd.to_numeric(factors[column], errors="coerce")

    factors["snapshot_date"] = factors["snapshot_date"].astype(str)
    factors["ticker"] = factors["ticker"].astype(str).str.upper().str.strip()

    for column in ["portfolio_return_pct", "spy_return_pct", "difference_vs_spy_pp"]:
        strategies[column] = pd.to_numeric(strategies[column], errors="coerce")
    strategies["snapshot_date"] = strategies["snapshot_date"].astype(str)
    strategies["strategy"] = strategies["strategy"].astype(str)
    strategies["selected_tickers"] = strategies["selected_tickers"].astype(str)

    # Use short, consistent names in the display layer.
    factors = factors.rename(columns={
        "snoa_debt_only": "snoa",
        "altman_z_operating_income": "altman_z",
        "earnings_yield_operating_income": "ey",
        "roc_operating_income": "roc",
        "snoa_debt_only_percentile": "snoa_percentile",
        "altman_z_operating_income_percentile": "altman_z_percentile",
        "earnings_yield_operating_income_percentile": "ey_percentile",
        "roc_operating_income_percentile": "roc_percentile"
    })

    return factors, strategies


try:
    all_results, all_strategies = load_results()
except Exception as error:
    st.error("The harmonized historical research files could not be loaded.")
    st.caption("The Back Office reads its checked-in research CSV files from the research folder.")
    st.exception(error)
    st.stop()


# ==========================================
# SNAPSHOT AND COMPANY CONTROLS
# ==========================================

st.subheader("🧪 Six-company factor-strategy pilot")
st.caption(
    "The first research panel follows six selected US retailers across four annual "
    "snapshots. Risk, Valuation, Quality and Overall scores rank these six companies; "
    "each strategy's hypothetical portfolio holds its top three."
)

control_one, control_two = st.columns([1, 2])
with control_one:
    selected_year = st.selectbox(
        "Choose a historical snapshot",
        list(SNAPSHOT_PERIODS.keys()),
        index=3,
        format_func=lambda year: f"July {year}"
    )

period = SNAPSHOT_PERIODS[selected_year]
snapshot_date = period["snapshot_date"]
results = all_results.loc[all_results["snapshot_date"] == snapshot_date].copy()
selections = all_strategies.loc[
    all_strategies["snapshot_date"] == snapshot_date
].copy()

if len(results) != 6 or len(selections) != 4:
    st.error(f"The {selected_year} snapshot is missing expected company or strategy rows.")
    st.stop()

with control_two:
    selected_ticker = st.selectbox(
        "Choose a company to investigate",
        sorted(results["ticker"].unique()),
        format_func=lambda ticker: f"{COMPANY_LABELS.get(ticker, ticker)} ({ticker})"
    )

company = results.loc[results["ticker"] == selected_ticker].iloc[0]
spy_return = float(selections["spy_return_pct"].iloc[0])
actual_return = float(company["forward_return_pct"])
return_difference = actual_return - spy_return

st.caption(
    f"Financial snapshot: {snapshot_date} · Price start: {period['price_start']} · "
    f"One-year return endpoint: {period['return_end']} · SPY: {spy_return:+.2f}%"
)
st.caption(period["note"])


# ==========================================
# COMPANY RESULT
# ==========================================

st.divider()
st.subheader(f"🏷️ {COMPANY_LABELS.get(selected_ticker, selected_ticker)}: prediction vs. reality")
st.caption(
    "The score and rank are calculated using only the six companies in this historical "
    "snapshot. The actual return happened after the snapshot and was not known when the "
    "hypothetical selections were made."
)

metric_one, metric_two, metric_three = st.columns(3)
with metric_one:
    st.metric("Actual one-year return", f"{actual_return:+.2f}%")
with metric_two:
    st.metric("SPY benchmark return", f"{spy_return:+.2f}%")
with metric_three:
    st.metric("Difference vs. SPY", f"{return_difference:+.2f} pp")

st.markdown("### How did each strategy view this company?")

strategy_comparison_rows = []
for strategy in STRATEGY_OPTIONS:
    score_column = STRATEGY_SCORE_COLUMNS[strategy]
    ranked = results.sort_values(
        [score_column, "ticker"],
        ascending=[False, True],
        na_position="last"
    ).reset_index(drop=True)
    matches = ranked.index[ranked["ticker"] == selected_ticker].tolist()
    rank = matches[0] + 1 if matches else None
    strategy_comparison_rows.append({
        "Strategy": strategy,
        "Model score": (
            f"{float(company[score_column]):.2f}/100"
            if pd.notna(company[score_column]) else "Unavailable"
        ),
        "Rank (of 6)": f"{rank} of 6" if rank is not None else "Unranked",
        "Would it pick this company?": "Yes — top 3" if rank is not None and rank <= 3 else "No",
        "Actual one-year return": f"{actual_return:+.2f}%"
    })

st.dataframe(
    pd.DataFrame(strategy_comparison_rows),
    hide_index=True,
    use_container_width=True
)

st.markdown("### What went into the prediction?")
with st.expander("See the company's individual factor scores"):
    factor_rows = [
        ("NWC / Total Assets", "nwc_to_assets", "nwc_to_assets_percentile", "Higher is better"),
        ("STA", "sta", "sta_percentile", "Lower is better"),
        ("SNOA", "snoa", "snoa_percentile", "Lower is better"),
        ("CFOA", "cfoa", "cfoa_percentile", "Higher is better"),
        ("Altman Z", "altman_z", "altman_z_percentile", "Higher is better"),
        ("Book-to-Market", "bm", "bm_percentile", "Higher is better"),
        ("Earnings Yield", "ey", "ey_percentile", "Higher is better"),
        ("Return on Capital", "roc", "roc_percentile", "Higher is better"),
        ("Margin Stability", "ms", "ms_percentile", "Higher is better"),
        ("Margin Growth", "mg", "mg_percentile", "Higher is better")
    ]
    detail_rows = []
    percentage_factors = {
        "nwc_to_assets", "sta", "snoa", "cfoa", "bm", "ey", "roc", "mg"
    }
    for label, value_column, percentile_column, direction in factor_rows:
        value = company.get(value_column)
        percentile = company.get(percentile_column)
        if pd.isna(value):
            displayed_value = "Unavailable"
        elif value_column in percentage_factors:
            displayed_value = f"{float(value):.2%}"
        else:
            displayed_value = f"{float(value):.2f}"
        detail_rows.append({
            "Factor": label,
            "Company value": displayed_value,
            "Peer percentile": f"{float(percentile):.1f}" if pd.notna(percentile) else "—",
            "Direction": direction
        })
    st.dataframe(pd.DataFrame(detail_rows), hide_index=True, use_container_width=True)


# ==========================================
# PORTFOLIO-LEVEL CONTEXT FOR SELECTED YEAR
# ==========================================

st.divider()
st.subheader(f"📊 {selected_year} strategy portfolios")

chart_data = selections[["strategy", "portfolio_return_pct"]].copy()
chart_data = pd.concat([
    chart_data,
    pd.DataFrame([{"strategy": "SPY benchmark", "portfolio_return_pct": spy_return}])
], ignore_index=True)
chart = px.bar(
    chart_data,
    x="strategy",
    y="portfolio_return_pct",
    text="portfolio_return_pct",
    category_orders={"strategy": STRATEGY_OPTIONS + ["SPY benchmark"]}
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
    yaxis_title="One-year adjusted total return",
    yaxis_ticksuffix="%",
    showlegend=False,
    margin=dict(l=10, r=10, t=25, b=10)
)
chart.update_yaxes(gridcolor="#E8E5DC", zeroline=True, zerolinecolor="#B9B7AC")
chart.update_xaxes(showgrid=False)
st.plotly_chart(chart, use_container_width=True)

selected_strategy = st.selectbox(
    "See which companies this strategy selected",
    STRATEGY_OPTIONS,
    index=3,
    key="portfolio_strategy"
)
selected_strategy_row = selections.loc[
    selections["strategy"] == selected_strategy
].iloc[0]
picked_tickers = selected_strategy_row["selected_tickers"].split(";")
picked_rows = results.set_index("ticker").loc[picked_tickers].reset_index()
picked_rows.insert(0, "Selection rank", range(1, len(picked_rows) + 1))
picked_rows["Company"] = picked_rows["ticker"].map(COMPANY_LABELS)
picked_rows["Actual one-year return"] = picked_rows["forward_return_pct"].map(
    lambda value: f"{value:+.2f}%"
)
st.dataframe(
    picked_rows[["Selection rank", "Company", "ticker", "Actual one-year return"]].rename(
        columns={"ticker": "Ticker"}
    ),
    hide_index=True,
    use_container_width=True
)
st.metric(
    "Equal-weight portfolio return",
    f"{float(selected_strategy_row['portfolio_return_pct']):+.2f}%",
    f"{float(selected_strategy_row['difference_vs_spy_pp']):+.2f} pp vs. SPY"
)


# ==========================================
# ALL FOUR SNAPSHOTS
# ==========================================

st.divider()
st.subheader("🗓️ Compare all four years")
st.caption(
    "Each row is a separate one-year holding period. The average and median below "
    "are descriptive summaries of four separate periods, not compounded portfolio returns."
)

comparison = all_strategies.copy()
comparison["Snapshot"] = comparison["snapshot_date"].str.slice(0, 4)
comparison["Top three"] = comparison["selected_tickers"].str.replace(";", ", ", regex=False)
comparison["Portfolio return"] = comparison["portfolio_return_pct"].map(lambda value: f"{value:+.2f}%")
comparison["SPY return"] = comparison["spy_return_pct"].map(lambda value: f"{value:+.2f}%")
comparison["Difference vs. SPY"] = comparison["difference_vs_spy_pp"].map(lambda value: f"{value:+.2f} pp")
comparison["strategy"] = pd.Categorical(
    comparison["strategy"], categories=STRATEGY_OPTIONS, ordered=True
)
comparison = comparison.sort_values(["snapshot_date", "strategy"])
st.dataframe(
    comparison[["Snapshot", "strategy", "Top three", "Portfolio return", "SPY return", "Difference vs. SPY"]].rename(
        columns={"strategy": "Strategy"}
    ),
    hide_index=True,
    use_container_width=True
)

summary_rows = []
for strategy in STRATEGY_OPTIONS:
    rows = all_strategies.loc[all_strategies["strategy"] == strategy]
    summary_rows.append({
        "Strategy": strategy,
        "Average return": rows["portfolio_return_pct"].mean(),
        "Median return": rows["portfolio_return_pct"].median(),
        "Periods beating SPY": int((rows["difference_vs_spy_pp"] > 0).sum())
    })
spy_by_period = all_strategies.groupby("snapshot_date")["spy_return_pct"].first()
summary_rows.append({
    "Strategy": "SPY",
    "Average return": spy_by_period.mean(),
    "Median return": spy_by_period.median(),
    "Periods beating SPY": "—"
})
summary = pd.DataFrame(summary_rows)
summary["Average return"] = summary["Average return"].map(lambda value: f"{value:+.2f}%")
summary["Median return"] = summary["Median return"].map(lambda value: f"{value:+.2f}%")
summary["Periods beating SPY"] = summary["Periods beating SPY"].map(
    lambda value: f"{value} of 4" if isinstance(value, int) else value
)
with st.expander("See four-period averages and medians"):
    st.dataframe(summary, hide_index=True, use_container_width=True)


# ==========================================
# COMPANY HISTORY ACROSS ALL FOUR SNAPSHOTS
# ==========================================

st.divider()
st.subheader(f"🔎 {COMPANY_LABELS.get(selected_ticker, selected_ticker)} across all four snapshots")
st.caption(
    "This view follows the selected company through every historical snapshot. "
    "Each strategy row shows its score, rank within the six-company pilot, whether "
    "it would have selected the company, and the subsequent realized return."
)

company_history_rows = []
for history_date in sorted(all_results["snapshot_date"].unique()):
    history_results = all_results.loc[
        all_results["snapshot_date"] == history_date
    ].copy()
    history_company_rows = history_results.loc[
        history_results["ticker"] == selected_ticker
    ]
    if history_company_rows.empty:
        continue
    history_company = history_company_rows.iloc[0]
    history_strategies = all_strategies.loc[
        all_strategies["snapshot_date"] == history_date
    ]

    for history_strategy in STRATEGY_OPTIONS:
        score_column = STRATEGY_SCORE_COLUMNS[history_strategy]
        ranked_history = history_results.sort_values(
            [score_column, "ticker"],
            ascending=[False, True],
            na_position="last"
        ).reset_index(drop=True)
        rank_matches = ranked_history.index[
            ranked_history["ticker"] == selected_ticker
        ].tolist()
        history_rank = rank_matches[0] + 1 if rank_matches else None

        strategy_history_rows = history_strategies.loc[
            history_strategies["strategy"] == history_strategy
        ]
        if strategy_history_rows.empty:
            continue
        selected_history_tickers = str(
            strategy_history_rows.iloc[0]["selected_tickers"]
        ).split(";")
        was_selected = selected_ticker in selected_history_tickers

        company_history_rows.append({
            "Snapshot": history_date[:4],
            "Strategy": history_strategy,
            "Score": (
                f"{float(history_company[score_column]):.2f}/100"
                if pd.notna(history_company[score_column]) else "—"
            ),
            "Rank (of 6)": (
                f"{history_rank} of 6" if history_rank is not None else "Unranked"
            ),
            "Selected in top 3": "Yes" if was_selected else "No",
            "Actual one-year return": f"{float(history_company['forward_return_pct']):+.2f}%",
            "SPY return": (
                f"{float(strategy_history_rows.iloc[0]['spy_return_pct']):+.2f}%"
            ),
            "Company vs. SPY": (
                f"{float(history_company['forward_return_pct']) - float(strategy_history_rows.iloc[0]['spy_return_pct']):+.2f} pp"
            ),
        })

company_history = pd.DataFrame(company_history_rows)
if not company_history.empty:
    st.dataframe(
        company_history,
        hide_index=True,
        use_container_width=True
    )
else:
    st.warning("No historical company observations were available for this selection.")


# ==========================================
# METHODOLOGY AND LIMITATIONS
# ==========================================

with st.expander("How this example works"):
    st.markdown(
        f"""
        - **Financial snapshot:** {snapshot_date}. The selected annual filing was available
          before this date.
        - **Price start:** {period['price_start']}; **return endpoint:** {period['return_end']}.
        - **Selection rule:** each strategy selects its three highest-scoring companies.
        - **Weighting:** equal one-third weights for the three selected companies.
        - **Return convention:** Yahoo adjusted-close returns, incorporating splits and
          dividends. Dividends are not added a second time.
        - **Benchmark:** SPY over the same holding period.
        - **EBIT:** filing-reported operating income, or AutoZone's comparable operating
          profit, is used as a consistent proxy for Earnings Yield, ROC and Altman Z.
          Historical Yahoo EBIT parity has not been verified.
        - **Debt and leases:** ordinary borrowings and debt are used in the debt-only
          calculations. Finance lease liabilities are separately verified from all
          24 selected 10-Ks and excluded from ordinary debt. Preferred stock is zero
          across the 24 observations, with evidence strength recorded in the research register.
        """
    )

with st.expander("Important limitations"):
    st.markdown(
        """
        - Only six companies from the current app universe are included, creating
          survivorship/current-universe bias.
        - Percentile scores are relative to these six pilot companies, not the full
          category peer universe used by the live Store.
        - Four annual snapshots are a very small sample and do not establish predictive
          power or statistical significance.
        - Filed operating income is a consistent EBIT proxy, not authenticated parity
          with historical Yahoo EBIT.
        - Some historical financial inputs and field mappings remain reconstructed
          from filings; the normalized inputs and verification registers document them.
        - The four-period averages and medians summarize separate one-year periods;
          they are not a compounded portfolio track record.
        - Transaction costs, slippage, taxes, cash drag and rebalancing are not modelled.
        - The top-three equal-weight rule is a demonstration choice, not an optimized
          portfolio or investment recommendation.
        """
    )

# ==========================================
# BROADER US COMPANY-LEVEL RETURN SAMPLE
# ==========================================

st.divider()
st.subheader("🌎 Broader US company results")
st.caption(
    "This section adds 152 additional US companies to the six-stock factor-strategy "
    "pilot above. It shows each company's realized one-year adjusted total return "
    "and an equal-weight broad-universe reference; it does not reconstruct factor "
    "scores or historical rankings for these 152 companies."
)


@st.cache_data
def load_broad_company_backtest():
    returns = pd.read_csv(
        "research/us_152_coverage_audit/US_152_COMPANY_BACKTEST_RETURNS.csv"
    )
    universe_summary = pd.read_csv(
        "research/us_152_coverage_audit/US_152_UNIVERSE_BACKTEST_SUMMARY.csv"
    )
    numeric_columns = [
        "company_total_return_pct",
        "spy_total_return_pct",
        "excess_return_vs_spy_pp",
    ]
    for column in numeric_columns:
        returns[column] = pd.to_numeric(returns[column], errors="coerce")
    for column in [
        "equal_weight_universe_return_pct",
        "median_company_return_pct",
        "spy_total_return_pct",
        "equal_weight_excess_vs_spy_pp",
    ]:
        universe_summary[column] = pd.to_numeric(
            universe_summary[column], errors="coerce"
        )
    returns["snapshot_date"] = returns["snapshot_date"].astype(str)
    universe_summary["snapshot_date"] = universe_summary["snapshot_date"].astype(str)
    returns["ticker"] = returns["ticker"].astype(str).str.upper().str.strip()
    return returns, universe_summary


try:
    broad_returns, broad_universe_summary = load_broad_company_backtest()
except Exception as error:
    st.warning(
        "The broader 152-company return files are not available yet. "
        "The six-company factor-strategy pilot above remains available."
    )
    st.caption(str(error))
else:
    broad_snapshots = sorted(broad_returns["snapshot_date"].unique())
    broad_year = st.selectbox(
        "Choose a broader-sample snapshot",
        broad_snapshots,
        format_func=lambda value: f"July {value[:4]}",
        key="broad_company_snapshot",
    )
    broad_period = broad_returns.loc[
        broad_returns["snapshot_date"] == broad_year
    ].copy()
    broad_valid = broad_period.dropna(
        subset=["company_total_return_pct"]
    ).copy()
    broad_summary_row = broad_universe_summary.loc[
        broad_universe_summary["snapshot_date"] == broad_year
    ].iloc[0]

    broad_metric_columns = st.columns(4)
    with broad_metric_columns[0]:
        st.metric(
            "Companies with returns",
            f"{int(broad_summary_row['companies_with_returns'])} / "
            f"{int(broad_summary_row['companies_in_universe'])}",
        )
    with broad_metric_columns[1]:
        st.metric(
            "Equal-weight sample return",
            f"{broad_summary_row['equal_weight_universe_return_pct']:+.2f}%",
        )
    with broad_metric_columns[2]:
        st.metric(
            "SPY return",
            f"{broad_summary_row['spy_total_return_pct']:+.2f}%",
        )
    with broad_metric_columns[3]:
        st.metric(
            "Difference vs. SPY",
            f"{broad_summary_row['equal_weight_excess_vs_spy_pp']:+.2f} pp",
        )

    broad_ticker = st.selectbox(
        "Choose a company to inspect across all years",
        sorted(broad_returns["ticker"].unique()),
        format_func=lambda ticker: (
            f"{broad_returns.loc[broad_returns['ticker'] == ticker, 'company'].iloc[0]} ({ticker})"
        ),
        key="broad_company_ticker",
    )
    broad_company_history = broad_returns.loc[
        broad_returns["ticker"] == broad_ticker
    ].sort_values("snapshot_date").copy()
    broad_company = broad_period.loc[
        broad_period["ticker"] == broad_ticker
    ]

    if broad_company.empty or pd.isna(broad_company.iloc[0]["company_total_return_pct"]):
        st.warning(
            f"No valid company return is available for {broad_ticker} in the "
            f"July {broad_year[:4]} period. The history table below shows its "
            "available observations across all four periods."
        )
    else:
        broad_company = broad_company.iloc[0]
        company_metric_columns = st.columns(3)
        with company_metric_columns[0]:
            st.metric(
                "Company one-year return",
                f"{broad_company['company_total_return_pct']:+.2f}%",
            )
        with company_metric_columns[1]:
            st.metric(
                "SPY over the period",
                f"{broad_company['spy_total_return_pct']:+.2f}%",
            )
        with company_metric_columns[2]:
            st.metric(
                "Difference vs. SPY",
                f"{broad_company['excess_return_vs_spy_pp']:+.2f} pp",
            )

        st.caption(
            f"Observed price window: {broad_company['entry_date']} to "
            f"{broad_company['exit_date']}. Returns use Yahoo adjusted close, including "
            "split and dividend adjustments; dividends are not added separately."
        )

    st.markdown(f"#### {broad_ticker}: four-period return history")
    history_display = broad_company_history[
        [
            "snapshot_date",
            "entry_date",
            "exit_date",
            "company_total_return_pct",
            "spy_total_return_pct",
            "excess_return_vs_spy_pp",
            "status",
        ]
    ].copy()
    history_display["Snapshot"] = history_display["snapshot_date"].str.slice(0, 4)
    history_display["Company return"] = history_display[
        "company_total_return_pct"
    ].map(lambda value: f"{value:+.2f}%" if pd.notna(value) else "Unavailable")
    history_display["SPY return"] = history_display[
        "spy_total_return_pct"
    ].map(lambda value: f"{value:+.2f}%" if pd.notna(value) else "—")
    history_display["Difference vs. SPY"] = history_display[
        "excess_return_vs_spy_pp"
    ].map(lambda value: f"{value:+.2f} pp" if pd.notna(value) else "—")
    history_display = history_display.rename(
        columns={
            "entry_date": "Price start",
            "exit_date": "Price end",
            "status": "Data status",
        }
    )
    st.dataframe(
        history_display[
            [
                "Snapshot",
                "Price start",
                "Price end",
                "Company return",
                "SPY return",
                "Difference vs. SPY",
                "Data status",
            ]
        ],
        hide_index=True,
        use_container_width=True,
    )

    broad_table = broad_valid.sort_values(
        "company_total_return_pct", ascending=False
    ).copy()
    broad_table = broad_table[
        [
            "ticker",
            "company",
            "category",
            "company_total_return_pct",
            "spy_total_return_pct",
            "excess_return_vs_spy_pp",
        ]
    ].rename(
        columns={
            "ticker": "Ticker",
            "company": "Company",
            "category": "Retail category",
            "company_total_return_pct": "Company return (%)",
            "spy_total_return_pct": "SPY return (%)",
            "excess_return_vs_spy_pp": "Difference vs. SPY (pp)",
        }
    )
    st.dataframe(
        broad_table,
        hide_index=True,
        use_container_width=True,
    )

    st.caption(
        "The equal-weight sample return is the average of companies with complete "
        "price endpoints in that period. The available company count varies by year. "
        "This fixed current-universe sample has survivorship bias and excludes "
        "transaction costs, taxes and slippage."
    )

st.divider()
st.caption(
    "The Retail Stock Shop · The Back Office | Exploratory historical research only · "
    "Six-company factor pilot and 152-company return panel"
)
