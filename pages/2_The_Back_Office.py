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
    background: linear-gradient(180deg, #526B55 0%, #435B49 100%);
    border-right: 1px solid #405744;
}
section[data-testid="stSidebar"] * { color: #FFFDF7; }

/* SIDEBAR EXPANDERS: dark text on the light panel, while labels outside
   expanders remain white on the sage-green sidebar. */
section[data-testid="stSidebar"] div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D7E0D2 !important;
    border-radius: 10px !important;
}
section[data-testid="stSidebar"] div[data-testid="stExpander"] summary,
section[data-testid="stSidebar"] div[data-testid="stExpander"] summary * {
    color: #344D3B !important;
    background-color: #F1F4EC !important;
}
section[data-testid="stSidebar"] div[data-testid="stExpander"] [data-testid="stExpanderDetails"],
section[data-testid="stSidebar"] div[data-testid="stExpander"] .streamlit-expanderContent {
    background-color: #FFFFFF !important;
}
section[data-testid="stSidebar"] div[data-testid="stExpander"] [data-testid="stExpanderDetails"] *,
section[data-testid="stSidebar"] div[data-testid="stExpander"] .streamlit-expanderContent * {
    color: #343B35 !important;
}

section[data-testid="stSidebar"] [data-baseweb="select"] input,
section[data-testid="stSidebar"] [data-baseweb="select"] [role="combobox"] {
    color: #343B35 !important;
}
section[data-testid="stSidebar"] [data-baseweb="select"] [data-baseweb="tag"] * {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: #F1F2E9 !important; }
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E4E0D4;
    border-radius: 15px;
    padding: 16px;
    box-shadow: 0 3px 12px rgba(52, 77, 59, 0.035);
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

/* RECEIPT-PAPER BACK OFFICE */
.stApp {
    background-color: #F0EEE7;
    background-image:
        radial-gradient(ellipse at 12% 10%, rgba(229,237,225,0.55), transparent 30%),
        radial-gradient(ellipse at 90% 82%, rgba(244,226,227,0.36), transparent 28%);
}
.main .block-container {
    background: #FFFEFA;
    border-left: 1px dashed #D8D1C1;
    border-right: 1px dashed #D8D1C1;
    box-shadow: 0 8px 28px rgba(58,55,45,0.07);
    position: relative;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.main .block-container::before,
.main .block-container::after {
    content: "";
    display: block;
    height: 9px;
    margin-left: -1.5rem;
    margin-right: -1.5rem;
    background: radial-gradient(circle at 5px 0, transparent 5px, #FFFEFA 5.5px) 0 0 / 12px 10px repeat-x;
}
.main .block-container::before { margin-top: -2rem; margin-bottom: 1.2rem; }
.main .block-container::after { margin-top: 2rem; margin-bottom: -2.2rem; }
.receipt-header {
    background: #FFFEFA;
    border-top: 2px dashed #C9C2B3;
    border-bottom: 2px dashed #C9C2B3;
    padding: 22px 24px;
    margin-bottom: 18px;
    text-align: center;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    position: relative;
    border-left: 1px solid #D8D1C1;
    border-right: 1px solid #D8D1C1;
    box-shadow: 0 5px 0 #E9E4D9, 0 8px 15px rgba(58,55,45,.06);
}
.receipt-header:before {
    content: "";
    display: block;
    width: 92px;
    height: 12px;
    margin: -22px auto 12px;
    border: 2px solid #A9A18F;
    border-bottom: 0;
    border-radius: 8px 8px 0 0;
    background: #E8E3D8;
}
.receipt-kicker {
    display: inline-block;
    color: #526052;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.8px;
    border: 1px solid #C9C2B3;
    padding: 5px 12px;
    margin-bottom: 5px;
    transform: rotate(-1deg);
}
.receipt-header h1 {
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace !important;
    letter-spacing: 1px;
    text-transform: uppercase;
    font-size: 30px !important;
}
.receipt-header p { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
.main .block-container hr { border-top: 1px dashed #C9C2B3; }

/* FILE-FOLDER TABS: visual labels for the research desk sections. */
.research-folder-tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: end;
    margin: 18px 0 22px;
    border-bottom: 2px solid #D8D1C1;
}
.research-folder-tabs span {
    display: inline-block;
    padding: 8px 13px 7px;
    color: #526052;
    background: #E7EDE2;
    border: 1px solid #CFD8C9;
    border-bottom: 0;
    border-radius: 8px 8px 0 0;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: .7px;
    text-transform: uppercase;
}
.research-folder-tabs span:nth-child(2) { background: #F7EDE5; border-color: #E9D8CA; }
.research-folder-tabs span:nth-child(3) { background: #F5E8E9; border-color: #E8D4D6; }
.research-section-stamp {
    display: inline-block;
    margin: 5px 0 7px;
    padding: 3px 8px;
    border: 1px solid #B8C6B1;
    border-radius: 4px;
    color: #526B55;
    font-size: 9px;
    font-weight: 850;
    letter-spacing: 1.2px;
    transform: rotate(-1deg);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="receipt-header">
    <div class="receipt-kicker">✦ RESEARCH DESK · RECORDS & RESULTS ✦</div>
    <h1 style="color:#344D3B;font-size:36px;margin:6px 0;">
        🗂️ The Back Office
    </h1>
    <p style="color:#526052;font-size:16px;margin:0;">
        See what our strategies selected — and what happened next.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="research-folder-tabs" aria-hidden="true">
    <span>📁 Full Model Results</span>
    <span>📁 Two-Factor Results</span>
    <span>📁 Historical Returns</span>
</div>
""", unsafe_allow_html=True)

st.info(
    "**How to use this page:** Each folder contains a different kind of historical information. "
    "**Full Model Results** shows how the complete scoring model ranked a six-company sample. "
    "**Two-Factor Results** shows a separate, simpler strategy using only two measurements. "
    "**Historical Stock Returns** shows how individual company shares performed; it does not "
    "show selections made by the full scoring model."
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
# RESEARCH FILES — ORGANIZED INTO THREE DESKS
# ==========================================

full_model_tab, two_factor_tab, history_tab = st.tabs([
    "🧾 Full Model Results",
    "🧮 Two-Factor Results",
    "📈 Historical Stock Returns",
])

with full_model_tab:
    # ==========================================
    # SNAPSHOT AND COMPANY CONTROLS
    # ==========================================

    st.markdown('<span class="research-section-stamp">FULL MODEL · 01</span>', unsafe_allow_html=True)
    st.subheader("🧾 Full investment model: historical results")
    st.caption(
        "This section shows the complete ten-factor scoring model applied to six retailers "
        "across four historical periods. For each period, companies are ranked separately "
        "by Risk, Valuation, Quality and Overall scores. Each strategy selects its top three. "
        "This is the completed full-model sample currently available here—not yet the full Store universe."
    )
    with st.expander("A quick guide to the numbers"):
        st.markdown(
            """
            - **Score:** how highly the model rates a company. Higher scores rank better.
            - **Rank:** the company's position compared with the other companies in this section.
            - **Top three:** the three highest-ranked companies selected by that strategy.
            - **One-year return:** how much an investment gained or lost over the following year.
            - **SPY:** an exchange-traded fund that tracks the S&P 500; used here as a market comparison.
            - **pp:** percentage points—the difference between two percentage returns.
            """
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
    chart_data["result_type"] = chart_data["strategy"].map(
        lambda name: "Market benchmark" if name == "SPY benchmark" else "Strategy"
    )
    chart = px.bar(
        chart_data,
        x="portfolio_return_pct",
        y="strategy",
        orientation="h",
        text="portfolio_return_pct",
        color="result_type",
        color_discrete_map={
            "Strategy": "#789477",
            "Market benchmark": "#B58B68"
        },
        category_orders={"strategy": ["SPY benchmark"] + STRATEGY_OPTIONS}
    )
    chart.update_traces(
        texttemplate="%{text:+.2f}%",
        textposition="outside",
        cliponaxis=False
    )
    chart.update_layout(
        paper_bgcolor="#FAF8F2",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#465247"),
        xaxis_title="One-year adjusted total return",
        xaxis_ticksuffix="%",
        yaxis_title="",
        showlegend=False,
        margin=dict(l=10, r=45, t=20, b=10),
        bargap=0.32
    )
    chart.update_xaxes(gridcolor="#E8E5DC", zeroline=True, zerolinecolor="#8C8B80")
    chart.update_yaxes(showgrid=False, autorange="reversed")
    st.plotly_chart(chart, use_container_width=True)
    st.caption(
        "Bars extending right show gains; bars extending left show losses. "
        "The S&P 500 benchmark is shown separately for comparison."
    )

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
        "Each strategy row shows its score, rank within this six-company sample, whether "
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

    with st.expander("How these historical results were calculated"):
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

    with st.expander("What to keep in mind"):
        st.markdown(
            """
            - Only six companies from the current app universe are included, creating
              survivorship/current-universe bias.
            - Percentile scores are relative to these six companies in this historical sample, not the full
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

with two_factor_tab:
    # ==========================================

    st.divider()
    st.markdown('<span class="research-section-stamp">TWO-FACTOR · 02</span>', unsafe_allow_html=True)
    st.subheader("🧮 Two-factor strategy: 2022 results")
    st.caption(
        "This is a separate, simpler strategy using only two financial measurements: "
        "NWC / Total Assets and STA. It ranked a larger group of retailers using information "
        "available by June 2022, then measured the following year's stock returns. "
        "It is not the full ten-factor model shown in the first folder."
    )
    with st.expander("What makes this strategy different?"):
        st.markdown(
            "The first folder uses ten financial measurements grouped into Risk, Valuation "
            "and Quality. This folder uses only **two** measurements, so it is a separate, "
            "simpler approach. Its results should not be treated as the performance of the "
            "full investment model."
        )

    @st.cache_data
    def load_expanded_2022_results():
        results = pd.read_csv("research/PILOT_2022_EXPANDED_TWO_FACTOR_RESULTS.csv")
        returns = pd.read_csv("research/ORIGINAL_130_COMPANY_ANNUAL_BACKTEST_RETURNS.csv")
        for column in [
            "rank", "nwc_to_assets_pct", "sta_pct", "nwc_percentile",
            "sta_percentile", "two_factor_score", "forward_return_pct",
        ]:
            results[column] = pd.to_numeric(results[column], errors="coerce")
        returns["snapshot_date"] = returns["snapshot_date"].astype(str)
        returns["spy_total_return_pct"] = pd.to_numeric(
            returns["spy_total_return_pct"], errors="coerce"
        )
        spy_rows = returns.loc[
            returns["snapshot_date"] == "2022-07-01", "spy_total_return_pct"
        ].dropna()
        if spy_rows.empty:
            raise ValueError("The July 2022 SPY benchmark return is missing.")
        return results.sort_values(["rank", "ticker"]), float(spy_rows.iloc[0])


    try:
        expanded_2022, expanded_2022_spy = load_expanded_2022_results()
    except Exception as error:
        st.error("The expanded 2022 two-factor results could not be loaded.")
        st.caption(str(error))
        st.exception(error)
        st.stop()

    expanded_top_three = expanded_2022.loc[
        expanded_2022["selected_top_three"].astype(str).str.upper().eq("TRUE")
    ].sort_values("rank")
    if len(expanded_top_three) != 3:
        st.error("The expanded 2022 study does not contain exactly three selected companies.")
        st.stop()

    expanded_portfolio_return = float(expanded_top_three["forward_return_pct"].mean())
    expanded_difference = expanded_portfolio_return - expanded_2022_spy
    study_metrics = st.columns(4)
    with study_metrics[0]:
        st.metric("Companies ranked", f"{expanded_2022['ticker'].nunique()}")
    with study_metrics[1]:
        st.metric("Top-three portfolio", f"{expanded_portfolio_return:+.2f}%")
    with study_metrics[2]:
        st.metric("SPY benchmark", f"{expanded_2022_spy:+.2f}%")
    with study_metrics[3]:
        st.metric("Difference vs. SPY", f"{expanded_difference:+.2f} pp")

    st.markdown("#### Top-three selections")
    top_three_display = expanded_top_three[
        ["rank", "ticker", "two_factor_score", "forward_return_pct"]
    ].rename(columns={
        "rank": "Rank",
        "ticker": "Ticker",
        "two_factor_score": "Two-factor score",
        "forward_return_pct": "One-year return (%)",
    })
    st.dataframe(top_three_display, hide_index=True, use_container_width=True)

    with st.expander("View the complete company ranking"):
        ranked_display = expanded_2022[
            [
                "rank", "ticker", "nwc_to_assets_pct", "sta_pct",
                "nwc_percentile", "sta_percentile", "two_factor_score",
                "forward_return_pct", "input_basis",
            ]
        ].rename(columns={
            "rank": "Rank",
            "ticker": "Ticker",
            "nwc_to_assets_pct": "NWC / Assets (%)",
            "sta_pct": "STA (%)",
            "nwc_percentile": "NWC percentile",
            "sta_percentile": "STA percentile",
            "two_factor_score": "Two-factor score",
            "forward_return_pct": "One-year return (%)",
            "input_basis": "Input notes",
        })
        st.dataframe(ranked_display, hide_index=True, use_container_width=True)

    st.caption(
        "This separate two-factor strategy uses the annual financial statements available by the June 30, 2022 "
        "cutoff and measures the following one-year adjusted-close return. It is a reduced "
        "two-factor model, not the full ten-factor app model. The top-three return is an "
        "equal-weight average; the benchmark is SPY over the same period. Historical price "
        "data is unofficial and revisable."
    )

with history_tab:
    st.divider()
    st.markdown('<span class="research-section-stamp">PRICE HISTORY · 03</span>', unsafe_allow_html=True)
    st.subheader("📈 Historical stock return records")
    st.caption(
        "This section shows how individual retailer stocks performed over four separate "
        "one-year periods. It includes company-by-company returns and a comparison with "
        "the S&P 500. These are historical stock returns—not results from applying the "
        "full ten-factor selection model to every company."
    )
    with st.expander("What am I looking at?"):
        st.markdown(
            "This is a record of what each stock actually returned over a year. It helps "
            "answer **'What happened to this company's share price?'** It does not answer "
            "**'Would our full model have chosen this company?'** because historical scores "
            "from the full model are only available for the smaller sample in the first folder."
        )

    @st.cache_data
    def load_original_130_backtest():
        returns = pd.read_csv(
            "research/ORIGINAL_130_COMPANY_ANNUAL_BACKTEST_RETURNS.csv"
        )
        audit = pd.read_csv("research/POINT_IN_TIME_FILING_DATE_AUDIT.csv")
        returns["snapshot_date"] = returns["snapshot_date"].astype(str)
        returns["ticker"] = returns["ticker"].astype(str).str.upper().str.strip()
        for column in [
            "company_total_return_pct",
            "spy_total_return_pct",
            "excess_return_vs_spy_pp",
        ]:
            returns[column] = pd.to_numeric(returns[column], errors="coerce")
        audit = audit.loc[audit["cohort"] == "original_130"].copy()
        return returns, audit


    try:
        original_returns, original_audit = load_original_130_backtest()
    except Exception as error:
        st.error("The historical stock-return research files could not be loaded.")
        st.caption(str(error))
        st.stop()

    expected_companies = int(original_audit["ticker"].nunique())
    expected_rows = expected_companies * 4
    usable_rows = int(original_returns["company_total_return_pct"].notna().sum())
    identity_review_rows = int(
        original_returns["status"].astype(str).str.upper().eq("IDENTITY_REVIEW").sum()
    )
    full_factor_companies = 6

    progress_metrics = st.columns(4)
    with progress_metrics[0]:
        st.metric("Companies with return records", f"{expected_companies}")
    with progress_metrics[1]:
        st.metric("Company-year return rows", f"{len(original_returns)} / {expected_rows}")
    with progress_metrics[2]:
        st.metric("Usable company returns", f"{usable_rows} / {expected_rows}")
    with progress_metrics[3]:
        st.metric("Full-model sample", f"{full_factor_companies} / {expected_companies}")

    st.markdown("#### What information is included?")
    progress_table = pd.DataFrame([
        {"Workstream": "Historical company and ticker review", "Coverage": "130 / 130", "Status": "Completed"},
        {"Workstream": "Annual stock return records (4 periods)", "Coverage": f"{len(original_returns)} / {expected_rows} rows", "Status": "Consolidated"},
        {"Workstream": "Usable stock return records", "Coverage": f"{usable_rows} / {expected_rows}", "Status": "14 identity-review rows remain blank"},
        {"Workstream": "Full ten-factor historical scoring", "Coverage": "6 companies", "Status": "Completed for this sample; wider historical scoring is not yet available"},
        {"Workstream": "Separate two-factor strategy", "Coverage": "140-company result set", "Status": "Completed separately"},
    ])
    st.dataframe(progress_table, hide_index=True, use_container_width=True)
    st.caption(
        f"{identity_review_rows} return rows are intentionally withheld pending historical "
        "security/ticker identity review. No current ticker price series is substituted "
        "for an unresolved historical security."
    )

    st.markdown("#### Company-by-company annual stock returns")
    snapshot_options = sorted(original_returns["snapshot_date"].unique())
    selected_original_snapshot = st.selectbox(
        "Choose a historical snapshot",
        snapshot_options,
        format_func=lambda value: f"July {value[:4]}",
        key="original_130_snapshot",
    )
    period_returns = original_returns.loc[
        original_returns["snapshot_date"] == selected_original_snapshot
    ].copy()
    period_valid = period_returns.dropna(subset=["company_total_return_pct"]).copy()

    year_metrics = st.columns(3)
    with year_metrics[0]:
        st.metric("Companies listed", f"{period_returns['ticker'].nunique()} / {expected_companies}")
    with year_metrics[1]:
        st.metric("Usable returns", f"{len(period_valid)}")
    with year_metrics[2]:
        year_identity_reviews = int(
            period_returns["status"].astype(str).str.upper().eq("IDENTITY_REVIEW").sum()
        )
        st.metric("Identity review", f"{year_identity_reviews}")

    ticker_choices = sorted(original_returns["ticker"].dropna().unique())
    selected_original_ticker = st.selectbox(
        "Choose a company to see its four-year stock return history",
        ticker_choices,
        key="original_130_ticker",
    )
    ticker_history = original_returns.loc[
        original_returns["ticker"] == selected_original_ticker
    ].sort_values("snapshot_date").copy()

    st.markdown(f"##### {selected_original_ticker}: annual return history")
    history_view = ticker_history[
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
    history_view["Snapshot"] = history_view["snapshot_date"].str[:4]
    history_view["Company return"] = history_view["company_total_return_pct"].map(
        lambda value: f"{value:+.2f}%" if pd.notna(value) else "Unavailable"
    )
    history_view["SPY return"] = history_view["spy_total_return_pct"].map(
        lambda value: f"{value:+.2f}%" if pd.notna(value) else "—"
    )
    history_view["Excess vs. SPY"] = history_view["excess_return_vs_spy_pp"].map(
        lambda value: f"{value:+.2f} pp" if pd.notna(value) else "—"
    )
    history_view = history_view.rename(
        columns={
            "entry_date": "Price start",
            "exit_date": "Price end",
            "status": "Data status",
        }
    )
    st.dataframe(
        history_view[
            [
                "Snapshot",
                "Price start",
                "Price end",
                "Company return",
                "SPY return",
                "Excess vs. SPY",
                "Data status",
            ]
        ],
        hide_index=True,
        use_container_width=True,
    )

    st.markdown(f"##### All recorded companies — July {selected_original_snapshot[:4]}")
    display_returns = period_returns.sort_values(
        "company_total_return_pct", ascending=False, na_position="last"
    ).copy()
    display_returns = display_returns[
        [
            "ticker",
            "company",
            "category",
            "company_total_return_pct",
            "spy_total_return_pct",
            "excess_return_vs_spy_pp",
            "status",
        ]
    ].rename(
        columns={
            "ticker": "Ticker",
            "company": "Company",
            "category": "Retail category",
            "company_total_return_pct": "Company return (%)",
            "spy_total_return_pct": "SPY return (%)",
            "excess_return_vs_spy_pp": "Excess vs. SPY (pp)",
            "status": "Data status",
        }
    )
    st.dataframe(display_returns, hide_index=True, use_container_width=True)

    st.caption(
        "Returns use Yahoo Finance adjusted close, which reflects split/dividend "
        "adjustments in the retrieved series; the source is unofficial and revisable. "
        "The annual holding periods are July-to-July. These are realized individual "
        "stock returns, not the returns of a factor-selected portfolio."
    )

st.divider()
st.caption(
    "The Retail Stock Shop · The Back Office | Exploratory historical research only · "
    "Full-model results + separate two-factor results + historical stock return records"
)
