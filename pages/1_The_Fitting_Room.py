import math

import streamlit as st

import numpy as np
import pandas as pd
import plotly.express as px
import yfinance as yf


# ==========================================
# PAGE STYLE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #FAF8F2;
    color: #343B35;
    background-image:
        radial-gradient(ellipse 210px 115px at 0% 0%, rgba(67,91,73,0.18) 0%, rgba(67,91,73,0.10) 42%, transparent 76%),
        radial-gradient(ellipse 210px 115px at 100% 0%, rgba(67,91,73,0.18) 0%, rgba(67,91,73,0.10) 42%, transparent 76%),
        repeating-linear-gradient(90deg, transparent 0px, transparent 17px, rgba(52,77,59,0.025) 19px, transparent 23px);
    background-repeat: no-repeat, no-repeat, repeat;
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
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] input {
    background-color: #FFFFFF;
    color: #343B35;
    border-color: #D8D3C5;
}
.stButton button {
    background-color: #344D3B !important;
    color: #FFFFFF !important;
    border: 1px solid #344D3B;
    border-radius: 8px;
}
.stButton button p, .stButton button span {
    color: #FFFFFF !important;
}
.store-header {
    background: linear-gradient(120deg, #E5EDE1 0%, #F5EBDD 58%, #F4E2E3 100%);
    padding: 28px 32px;
    border: 1px solid #D9E2D4;
    border-radius: 22px;
    margin-bottom: 18px;
    box-shadow: 0 5px 18px rgba(52, 77, 59, 0.06);
}
.store-header h1 {
    color: #344D3B !important;
    font-size: 36px;
    margin-bottom: 5px;
}
.store-header p {
    color: #526052 !important;
    font-size: 16px;
    margin-bottom: 0;
    line-height: 1.55;
}
.stButton button {
    border-radius: 10px !important;
    font-weight: 650 !important;
}
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E4E0D4;
    border-radius: 15px;
    padding: 15px;
    box-shadow: 0 3px 12px rgba(52, 77, 59, 0.035);
}

/* LARGE DRESSING-ROOM MIRROR SET INTO THE HEADER. */
.fitting-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 22px;
}
.fitting-header-copy { flex: 1; min-width: 0; }
.fitting-mirror-frame {
    flex: 0 0 112px;
    width: 112px;
    height: 148px;
    padding: 8px;
    border: 5px solid #A88768;
    border-radius: 58px 58px 18px 18px;
    background: linear-gradient(135deg, #E7D5BE, #B99572);
    box-shadow: inset 0 0 0 2px #F7EBDD, 0 5px 12px rgba(52,77,59,0.15);
}
.fitting-mirror-glass {
    width: 100%;
    height: 100%;
    border-radius: 44px 44px 10px 10px;
    border: 2px solid #FFFFFF;
    background:
        linear-gradient(115deg, rgba(255,255,255,.82) 0 18%, transparent 19% 57%, rgba(255,255,255,.36) 58% 66%, transparent 67%),
        linear-gradient(145deg, #F8F3EA, #D8E6DE 58%, #F2DCDD);
    box-shadow: inset 0 0 14px rgba(68,91,74,.12);
}
@media (max-width: 520px) {
    .fitting-mirror-frame { flex-basis: 76px; width: 76px; height: 108px; }
}
/* A little boutique clothing rail used between major sections. */
.clothing-rail {
    display: flex;
    align-items: center;
    gap: 7px;
    padding: 13px 16px 15px;
    margin: 4px 0 18px;
    background: linear-gradient(90deg, #F7EFE7, #F8F4EC, #F3E9E8);
    border: 1px solid #E8DCD1;
    border-radius: 13px;
}
.clothing-rail .rail-rod {
    height: 4px;
    flex: 1;
    background: #A88768;
    border-radius: 4px;
    box-shadow: 0 2px 0 rgba(90,66,48,.12);
}
.clothing-rail .hanger {
    display: block;
    flex: 0 0 38px;
    width: 38px;
    height: 34px;
    transform: none;
}
.clothing-rail .hanger svg {
    display: block;
    width: 38px;
    height: 34px;
    overflow: visible;
}
.clothing-rail .rail-label {
    color: #806B58;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.3px;
    white-space: nowrap;
    margin-left: 5px;
}
.fitting-room-note { color: #526052; }

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER AND DISCLAIMER
# ==========================================

st.markdown("""
<div class="store-header fitting-header">
    <div class="fitting-header-copy">
        <h1>🪞 The Fitting Room</h1>
        <p>Try before you invest. Explore historical performance and hypothetical outcomes.</p>
    </div>
    <div class="fitting-mirror-frame" aria-hidden="true"><div class="fitting-mirror-glass"></div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="clothing-rail" aria-hidden="true">
    <span class="rail-label">THE LOOK</span>
    <span class="rail-rod"></span>
    <span class="hanger"><svg viewBox="0 0 38 34" aria-hidden="true"><path d="M19 8 C19 5 21 3 23 3 C26 3 28 6 26 9 C25 11 22 12 20 13 L4 27 Q3 29 6 29 H32 Q35 29 34 27 L20 13" fill="none" stroke="#526B55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
    <span class="hanger"><svg viewBox="0 0 38 34" aria-hidden="true"><path d="M19 8 C19 5 21 3 23 3 C26 3 28 6 26 9 C25 11 22 12 20 13 L4 27 Q3 29 6 29 H32 Q35 29 34 27 L20 13" fill="none" stroke="#526B55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
    <span class="hanger"><svg viewBox="0 0 38 34" aria-hidden="true"><path d="M19 8 C19 5 21 3 23 3 C26 3 28 6 26 9 C25 11 22 12 20 13 L4 27 Q3 29 6 29 H32 Q35 29 34 27 L20 13" fill="none" stroke="#526B55" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
    <span class="rail-rod"></span>
</div>
""", unsafe_allow_html=True)

st.info(
    "**Important:** The Fitting Room is an educational tool, not a prediction or "
    "investment recommendation. Historical performance is not a reliable indicator "
    "of future results. Potential outcomes are simplified illustrations based on "
    "historical volatility; they are not forecasts, guarantees, or probabilities. "
    "You could lose some or all of your investment."
)


# ==========================================
# COMPANY DATA
# ==========================================

@st.cache_data
def load_company_list():
    companies = pd.read_csv("retail_company_scores.csv")
    companies = companies[["Company", "Ticker", "Country", "Category_Universe"]].copy()
    companies["Ticker"] = companies["Ticker"].astype(str).str.strip()
    companies = companies.dropna(subset=["Company", "Ticker"])
    companies = companies[companies["Ticker"] != ""]
    return companies.drop_duplicates(subset=["Ticker"]).sort_values("Company")


try:
    companies = load_company_list()
except Exception:
    st.error("We couldn't load the company list. Please check that retail_company_scores.csv is in the repository.")
    st.stop()

company_lookup = companies.set_index("Ticker").to_dict("index")
tickers = companies["Ticker"].tolist()


def company_label(ticker):
    company = company_lookup[ticker]
    return f"{company['Company']} ({ticker})"


# ==========================================
# HISTORICAL DATA
# ==========================================

@st.cache_data(ttl=21600, show_spinner=False)
def load_stock_history(ticker, period):
    stock = yf.Ticker(ticker)
    history = stock.history(
        period=period,
        interval="1d",
        auto_adjust=True,
        actions=True
    )

    currency = None
    try:
        currency = stock.fast_info.get("currency")
    except Exception:
        currency = None

    if not currency:
        currency = "CAD" if ticker.upper().endswith((".TO", ".V", ".CN")) else "USD"

    return history, currency


def prepare_stock_result(ticker, amount, period, years):
    history, currency = load_stock_history(ticker, period)

    if history is None or history.empty or "Close" not in history.columns:
        raise ValueError("Yahoo Finance did not return usable historical prices for this company.")

    close = pd.to_numeric(history["Close"], errors="coerce").dropna()
    close = close[close > 0].sort_index()

    if len(close) < 30:
        raise ValueError("There isn't enough historical price data to calculate a meaningful comparison.")

    daily_returns = close.pct_change().replace([np.inf, -np.inf], np.nan).dropna()
    if daily_returns.empty:
        raise ValueError("There isn't enough return data to calculate potential outcomes.")

    first_price = float(close.iloc[0])
    last_price = float(close.iloc[-1])
    total_return = last_price / first_price - 1
    historical_value = amount * (last_price / first_price)

    annualized_volatility = float(daily_returns.std(ddof=1) * math.sqrt(252))
    horizon_volatility = annualized_volatility * math.sqrt(years)

    pessimistic_value = amount * max(0, 1 - horizon_volatility)
    moderate_value = amount
    optimistic_value = amount * (1 + horizon_volatility)

    # Monthly adjusted prices create a readable chart while preserving the
    # company's growth path. The first observation is included explicitly.
    monthly_close = close.resample("ME").last().dropna()
    chart_prices = pd.concat([close.iloc[:1], monthly_close]).sort_index()
    chart_prices = chart_prices[~chart_prices.index.duplicated(keep="first")]

    elapsed_years = (chart_prices.index - close.index[0]).days / 365.25
    chart_data = pd.DataFrame({
        "Years": elapsed_years,
        "Return (%)": (chart_prices.values / first_price - 1) * 100
    })

    available_years = (close.index[-1] - close.index[0]).days / 365.25

    return {
        "ticker": ticker,
        "company": company_lookup[ticker]["Company"],
        "currency": currency,
        "amount": amount,
        "history": close,
        "chart": chart_data,
        "total_return": total_return,
        "historical_value": historical_value,
        "annualized_volatility": annualized_volatility,
        "pessimistic_value": pessimistic_value,
        "moderate_value": moderate_value,
        "optimistic_value": optimistic_value,
        "available_years": available_years,
        "selected_years": years
    }


def money(value, currency):
    return f"{currency} {value:,.2f}"


# ==========================================
# USER INPUTS
# ==========================================

st.subheader("👗 Choose your companies")
st.caption("Start with one company. Add another whenever you'd like to compare two investments.")

period_options = {
    "1 year": (1, "1y"),
    "3 years": (3, "3y"),
    "5 years": (5, "5y"),
    "10 years": (10, "10y")
}

setting_left, setting_right = st.columns(2)

with setting_left:
    first_ticker = st.selectbox(
        "Company 1",
        options=tickers,
        format_func=company_label,
        key="fitting_company_one"
    )
    first_amount = st.number_input(
        "Investment amount for Company 1",
        min_value=1.0,
        max_value=10000000.0,
        value=1000.0,
        step=100.0,
        key="fitting_amount_one"
    )

with setting_right:
    compare_enabled = st.toggle("➕ Add another company", value=False, key="fitting_compare_enabled")
    second_ticker = None
    second_amount = None

    if compare_enabled:
        available_tickers = [ticker for ticker in tickers if ticker != first_ticker]
        second_ticker = st.selectbox(
            "Company 2",
            options=available_tickers,
            format_func=company_label,
            key="fitting_company_two"
        )
        second_amount = st.number_input(
            "Investment amount for Company 2",
            min_value=1.0,
            max_value=10000000.0,
            value=1000.0,
            step=100.0,
            key="fitting_amount_two"
        )
    else:
        st.markdown(
            "<div style='padding:18px;border:1px dashed #C8D2C3;border-radius:12px;"
            "color:#657064;background:#FFFFFF;'>Your second fitting-room spot is waiting "
            "for another company.</div>",
            unsafe_allow_html=True
        )

period_label = st.radio(
    "How long would you like to explore?",
    options=list(period_options.keys()),
    horizontal=True,
    index=1,
    key="fitting_period"
)
holding_years, yahoo_period = period_options[period_label]

st.caption(
    "Each investment amount is entered in the selected company's trading currency. "
    "The shared chart compares percentage growth, so companies can be compared even "
    "when their starting amounts or trading currencies differ."
)


# ==========================================
# LOAD AND DISPLAY RESULTS
# ==========================================

selected = [(first_ticker, first_amount)]
if compare_enabled and second_ticker:
    selected.append((second_ticker, second_amount))

results = []
errors = []

with st.spinner("Opening the fitting room and retrieving historical market data..."):
    for ticker, amount in selected:
        try:
            results.append(
                prepare_stock_result(ticker, amount, yahoo_period, holding_years)
            )
        except Exception as error:
            errors.append((company_lookup[ticker]["Company"], str(error)))

if errors:
    for company_name, message in errors:
        st.warning(f"**{company_name}:** {message}")
    st.caption(
        "Historical data is supplied by Yahoo Finance and may occasionally be delayed, "
        "unavailable, or incomplete."
    )

if results:
    st.divider()
    st.subheader("📈 Historical performance")
    st.caption(
        f"Actual historical performance over the selected lookback period. "
        "The chart starts each investment at 0% so the growth paths are easy to compare."
    )

    plot_parts = []
    palette = ["#3985C8", "#D58B42"]
    for index, result in enumerate(results):
        chart_part = result["chart"].copy()
        chart_part["Company"] = result["company"]
        chart_part["Ticker"] = result["ticker"]
        plot_parts.append(chart_part)

    plot_data = pd.concat(plot_parts, ignore_index=True)

    fig = px.line(
        plot_data,
        x="Years",
        y="Return (%)",
        color="Company",
        color_discrete_sequence=palette,
        custom_data=["Ticker"]
    )
    fig.update_traces(
        mode="lines",
        line=dict(width=3),
        hovertemplate="<b>%{fullData.name}</b><br>Year %{x:.1f}<br>Return: %{y:.1f}%<extra></extra>"
    )
    fig.update_layout(
        paper_bgcolor="#FAF8F2",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#465247"),
        legend_title_text="Company",
        xaxis_title="Years since start",
        yaxis_title="Total return",
        yaxis_ticksuffix="%",
        hovermode="x unified",
        margin=dict(l=10, r=10, t=20, b=10)
    )
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(gridcolor="#E8E5DC", zeroline=True, zerolinecolor="#B9B7AC")
    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Historical prices use Yahoo Finance's adjusted closing prices, which account "
        "for stock splits and dividend adjustments where available. This approximates "
        "a dividend-reinvested total-return comparison; it does not represent every "
        "investor's actual trading experience."
    )

    st.subheader("🧾 What would the historical investment be worth?")
    metric_columns = st.columns(len(results))
    for column, result in zip(metric_columns, results):
        with column:
            st.markdown(f"**{result['company']} ({result['ticker']})**")
            st.metric(
                "Ending value",
                money(result["historical_value"], result["currency"]),
                delta=f"{result['total_return'] * 100:+.2f}%"
            )
            st.caption(
                f"Started with {money(result['amount'], result['currency'])}. "
                f"Data covers approximately {result['available_years']:.1f} years."
            )
            if result["available_years"] + 0.1 < holding_years:
                st.warning(
                    f"Only about {result['available_years']:.1f} years of history "
                    f"were available, shorter than the selected {holding_years}-year period."
                )

    st.divider()
    st.subheader("🪄 Potential Outcomes")
    st.caption(
        "These are simplified volatility-based illustrations, not predictions. "
        "The moderate scenario assumes the investment's value stays unchanged. "
        "The other scenarios apply a one-standard-deviation volatility range scaled "
        "to the selected holding period."
    )

    # Give each company the full page width. When two companies are selected,
    # stacking their outcome rows avoids squeezing six metrics into narrow columns.
    for result_index, result in enumerate(results):
        if result_index:
            st.divider()

        st.markdown(f"**{result['company']} ({result['ticker']})**")
        st.caption(
            f"Starting amount: {money(result['amount'], result['currency'])}"
        )

        pessimistic_delta = result["pessimistic_value"] - result["amount"]
        optimistic_delta = result["optimistic_value"] - result["amount"]

        outcome_left, outcome_middle, outcome_right = st.columns(3)
        outcomes = [
            (
                outcome_left, "🔻", "Pessimistic",
                result["pessimistic_value"], pessimistic_delta,
                "↓", "#B42332", "#FFF0F1"
            ),
            (
                outcome_middle, "➖", "Moderate",
                result["moderate_value"], 0,
                "→", "#687064", "#F1F1ED"
            ),
            (
                outcome_right, "🔺", "Optimistic",
                result["optimistic_value"], optimistic_delta,
                "↑", "#08745A", "#EAF7F1"
            ),
        ]

        for column, icon, label, value, change, arrow, color, background in outcomes:
            with column:
                st.markdown(
                    f"""
                    <div style="
                        background:{background};
                        border:1px solid #E4E1D8;
                        border-radius:12px;
                        padding:16px 14px;
                        min-height:142px;
                    ">
                        <div style="font-size:16px;font-weight:700;color:#465247;
                                    margin-bottom:14px;">{icon} {label}</div>
                        <div style="font-size:clamp(20px, 2.2vw, 30px);
                                    line-height:1.2;font-weight:700;color:#344D3B;
                                    overflow-wrap:anywhere;">
                            {money(value, result['currency'])}
                        </div>
                        <div style="font-size:16px;font-weight:600;color:{color};
                                    margin-top:12px;">
                            {arrow} {money(change, result['currency'])}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.caption(
            f"Historical annualized volatility used: "
            f"{result['annualized_volatility'] * 100:.1f}%."
        )

    with st.expander("How are Potential Outcomes calculated?"):
        st.markdown(
            "The Fitting Room calculates annualized volatility from daily changes "
            "in the adjusted historical price series. It then scales that volatility "
            "by the square root of the selected holding period to create an illustrative "
            "range around the starting amount. The moderate scenario assumes no change "
            "in value. No historical average return is treated as an expected future return. "
            "These scenarios are not forecasts, confidence intervals, or probabilities, "
            "and actual results can fall outside this range."
        )

st.divider()
st.caption(
    "The Retail Stock Shop · The Fitting Room | Historical market data supplied by Yahoo Finance"
)
