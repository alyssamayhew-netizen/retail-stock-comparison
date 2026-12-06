
import streamlit as st
import pandas as pd

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="The Retail Stock Shop",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

/* MAIN PAGE */
.stApp {
    background-color: #FAF8F2;
    color: #343B35;
}

/* GENERAL TEXT */
html, body, [class*="css"] {
    color: #343B35;
}

p, label, .stMarkdown, .stCaption {
    color: #465247;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #344D3B !important;
}

/* STORE HEADER */
.store-header {
    background: linear-gradient(120deg, #E5EDE1, #F5EBDD);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 20px;
}

.store-header h1 {
    color: #344D3B !important;
    font-size: 38px;
    margin-bottom: 5px;
}

.store-header p {
    color: #526052 !important;
    font-size: 16px;
}

.section-label {
    color: #526052 !important;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* SUMMARY METRIC CARDS */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #DEDCCF;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetricLabel"] {
    color: #526052 !important;
}

div[data-testid="stMetricValue"] {
    color: #344D3B !important;
    font-weight: 700;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #E5EDE1;
}

/* Sidebar text colours are applied to labels and captions only.
   Avoid a blanket rule that can override selected-filter chip text. */

section[data-testid="stSidebar"] label {
    color: #344D3B !important;
    font-weight: 600;
}

/* SIDEBAR INPUT BOXES */
section[data-testid="stSidebar"] input {
    background-color: #FFFFFF !important;
    color: #343B35 !important;
    border-color: #C8D2C3 !important;
}

/* MULTISELECT BOXES */
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border-color: #C8D2C3;
}

/* Selected filter chips use Streamlit's primaryColor from config.toml.
   No custom chip CSS here, so Streamlit can render its own readable label. */

/* DROPDOWN MENUS */
[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

[data-baseweb="menu"] * {
    color: #343B35 !important;
}

/* MAIN PAGE DROPDOWNS */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    color: #343B35;
    border-color: #D8D3C5;
}

/* DATAFRAME AND TABLE AREA */
div[data-testid="stDataFrame"] {
    border: 1px solid #DEDCCF;
    border-radius: 10px;
}

/* DIVIDERS */
hr {
    border-color: #D8D3C5;
}

/* EXPANDERS */
.streamlit-expanderHeader {
    color: #344D3B !important;
    font-weight: 600;
}

div[data-testid="stExpander"] {
    border-color: #D8D3C5;
    background-color: #FFFFFF;
}

/* BUTTONS */
.stButton button {
    background-color: #344D3B;
    color: #FFFFFF;
    border: 1px solid #344D3B;
    border-radius: 8px;
}

.stButton button:hover {
    background-color: #526B55;
    color: #FFFFFF;
    border-color: #526B55;
}

/* CAPTIONS */
.stCaption, [data-testid="stCaptionContainer"] {
    color: #657064 !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# STORE HEADER
# ==========================================

st.markdown("""
<div class="store-header">
    <div class="section-label">THE RETAIL STOCK SHOP</div>
    <h1>🛍️ Welcome to the Stock Shop</h1>
    <p>Browse, compare and discover retail companies
    through financial analysis.</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# LOAD COMPANY DATA
# ==========================================

@st.cache_data
def load_data():
    data = pd.read_csv("retail_company_scores.csv")

    data["Overall Rank"] = pd.to_numeric(
        data["Overall Rank"], errors="coerce"
    )

    for column in [
        "Risk Score",
        "Valuation Score",
        "Quality Score",
        "Overall Score"
    ]:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data["Country"] = data["Country"].replace({
        "Bermuda": "United States"
    })

    return data


try:
    df = load_data()
except Exception as error:
    st.error("We couldn't load the company data.")
    st.write("Check that retail_company_scores.csv is in the GitHub repository.")
    st.stop()
    
# ==========================================
# SUMMARY METRICS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🏬 Companies", len(df))

with col2:
    st.metric(
        "🌎 Countries",
        df["Country"].nunique()
    )

with col3:
    st.metric(
        "🛒 Retail Categories",
        df["Category_Universe"].nunique()
    )

with col4:
    st.metric(
        "⭐ Average Score",
        f"{df['Overall Score'].mean():.1f}"
    )


st.divider()


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🛍️ Shopping Aisles")
st.sidebar.caption("Find the companies you're interested in.")

search = st.sidebar.text_input(
    "🔎 Search companies or tickers",
    placeholder="Try Walmart or WMT"
)

countries = sorted(df["Country"].dropna().unique())

selected_countries = st.sidebar.multiselect(
    "🌎 Country",
    countries,
    default=countries
)

categories = sorted(
    df["Category_Universe"].dropna().unique()
)

selected_categories = st.sidebar.multiselect(
    "🛒 Retail category",
    categories,
    default=categories
)

ratings = [
    "Excellent",
    "Strong",
    "Above Average",
    "Average",
    "Below Average"
]

selected_ratings = st.sidebar.multiselect(
    "⭐ Overall rating",
    ratings,
    default=ratings
)

st.sidebar.divider()

st.sidebar.caption(
    "A higher Risk Score means a stronger financial risk profile."
)


# ==========================================
# FILTER COMPANY DATA
# ==========================================

filtered = df.copy()

filtered = filtered[
    filtered["Country"].isin(selected_countries)
]

filtered = filtered[
    filtered["Category_Universe"].isin(selected_categories)
]

filtered = filtered[
    filtered["Overall Rating"].astype(str).isin(selected_ratings)
]

if search:
    search_lower = search.lower()

    filtered = filtered[
        filtered["Company"].str.lower().str.contains(
            search_lower, na=False
        )
        |
        filtered["Ticker"].str.lower().str.contains(
            search_lower, na=False
        )
    ]


# ==========================================
# LEADERBOARD
# ==========================================

st.subheader("🏆 The Main Storefront")
st.caption(
    "Explore the retail companies ranked by their combined "
    "Risk, Valuation and Quality scores."
)

sort_options = {
    "Overall Rank": "Overall Rank",
    "Overall Score": "Overall Score",
    "Risk Score": "Risk Score",
    "Valuation Score": "Valuation Score",
    "Quality Score": "Quality Score"
}

sort_choice = st.selectbox(
    "Sort companies by",
    list(sort_options.keys())
)

sort_column = sort_options[sort_choice]

ascending = sort_column == "Overall Rank"

filtered = filtered.sort_values(
    sort_column,
    ascending=ascending
)

st.write(f"Showing **{len(filtered)} companies**")

leaderboard_columns = [
    "Overall Rank",
    "Company",
    "Ticker",
    "Country",
    "Category_Universe",
    "Risk Score",
    "Valuation Score",
    "Quality Score",
    "Overall Score",
    "Overall Rating"
]

leaderboard = filtered[leaderboard_columns].copy()

leaderboard = leaderboard.rename(columns={
    "Category_Universe": "Retail Category"
})

st.dataframe(
    leaderboard,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Overall Rank": st.column_config.NumberColumn(
            "Rank",
            format="%d"
        ),
        "Risk Score": st.column_config.NumberColumn(
            "Risk",
            format="%.1f"
        ),
        "Valuation Score": st.column_config.NumberColumn(
            "Valuation",
            format="%.1f"
        ),
        "Quality Score": st.column_config.NumberColumn(
            "Quality",
            format="%.1f"
        ),
        "Overall Score": st.column_config.NumberColumn(
            "Overall Score",
            format="%.2f"
        )
    }
)


# ==========================================
# COMPANY SPOTLIGHT
# ==========================================

st.divider()
st.subheader("🔎 Company Spotlight")
st.caption(
    "Choose a company to explore its financial results and the formula scores "
    "that contribute to its rankings."
)

company_options = sorted(df["Ticker"].dropna().astype(str).unique())

selected_ticker = st.selectbox(
    "Choose a company",
    company_options,
    format_func=lambda ticker: (
        f"{df.loc[df['Ticker'].astype(str) == ticker, 'Company'].iloc[0]} ({ticker})"
    ),
    key="spotlight_company"
)

company = df.loc[df["Ticker"].astype(str) == selected_ticker].iloc[0]

st.markdown(
    f"### {company['Company']}  ·  {company['Ticker']}"
)
st.caption(
    f"{company['Country']}  |  {company['Category_Universe']}"
)

spot1, spot2, spot3, spot4 = st.columns(4)

with spot1:
    st.metric("Overall rank", f"#{int(company['Overall Rank'])}" if pd.notna(company["Overall Rank"]) else "—")
with spot2:
    st.metric("Overall score", f"{company['Overall Score']:.2f}" if pd.notna(company["Overall Score"]) else "—")
with spot3:
    st.metric("Overall rating", str(company["Overall Rating"]))
with spot4:
    st.metric("Formula coverage", f"{int(company['Eligible Categories'])}/3 categories")

score1, score2, score3 = st.columns(3)

with score1:
    st.metric("🌿 Risk", f"{company['Risk Score']:.1f}" if pd.notna(company["Risk Score"]) else "—")
    st.caption(f"{int(company['Risk Formula Count'])} of 5 formulas available")
with score2:
    st.metric("🏷️ Valuation", f"{company['Valuation Score']:.1f}" if pd.notna(company["Valuation Score"]) else "—")
    st.caption(f"{int(company['Valuation Formula Count'])} of 2 formulas available")
with score3:
    st.metric("✨ Quality", f"{company['Quality Score']:.1f}" if pd.notna(company["Quality Score"]) else "—")
    st.caption(f"{int(company['Quality Formula Count'])} of 3 formulas available")

def formula_detail_table(row, formulas):
    detail_rows = []
    for formula_name, value_column, score_column in formulas:
        raw_value = row.get(value_column)
        formula_score = row.get(score_column)

        if pd.isna(raw_value):
            raw_display = "Not available"
        elif isinstance(raw_value, (int, float)):
            raw_display = f"{raw_value:,.4f}"
        else:
            raw_display = str(raw_value)

        if pd.isna(formula_score):
            score_display = "Not available"
        else:
            score_display = f"{formula_score:.1f}"

        detail_rows.append({
            "Formula": formula_name,
            "Financial result": raw_display,
            "Relative score": score_display
        })

    return pd.DataFrame(detail_rows)

risk_formulas = [
    ("NWC / Total Assets", "NWC / Total Assets", "NWC / Total Assets Score"),
    ("STA", "STA", "STA Score"),
    ("SNOA", "SNOA", "SNOA Score"),
    ("CFOA", "CFOA", "CFOA Score"),
    ("Altman Z", "Altman Z", "Altman Z Score")
]

valuation_formulas = [
    ("Book-to-Market (BM)", "BM", "BM Score"),
    ("Earnings Yield", "Earnings Yield", "Earnings Yield Score")
]

quality_formulas = [
    ("Return on Capital (ROC)", "ROC", "ROC Score"),
    ("Margin Stability (MS)", "MS", "MS Score"),
    ("Margin Growth (MG)", "MG", "MG Score")
]

with st.expander("📊 Risk formulas", expanded=True):
    st.dataframe(
        formula_detail_table(company, risk_formulas),
        use_container_width=True,
        hide_index=True
    )
    st.caption(
        f"CFOA history available: {company['CFOA Years']:.0f} years"
        if pd.notna(company["CFOA Years"]) else "CFOA history: Not available"
    )

with st.expander("🏷️ Valuation formulas", expanded=True):
    st.dataframe(
        formula_detail_table(company, valuation_formulas),
        use_container_width=True,
        hide_index=True
    )

with st.expander("✨ Quality formulas", expanded=True):
    st.dataframe(
        formula_detail_table(company, quality_formulas),
        use_container_width=True,
        hide_index=True
    )
    st.caption(
        f"Margin history available: {company['Margin Years']:.0f} years"
        if pd.notna(company["Margin Years"]) else "Margin history: Not available"
    )

st.caption(
    "Financial results are shown as recorded in the dataset. Relative scores "
    "are percentile-based comparison scores, not investment returns."
)


# ==========================================
# SCORING EXPLANATION
# ==========================================

st.divider()

with st.expander("ℹ️ How does the scoring system work?"):

    st.markdown("""
    Each company receives three main scores:

    - **Risk:** Measures financial risk and strength.
    - **Valuation:** Compares how attractively a company is valued.
    - **Quality:** Measures aspects of profitability and consistency.

    The overall score combines the three categories equally:

    - Risk: 33.33%
    - Valuation: 33.33%
    - Quality: 33.33%

    Formula scores use retail-industry percentiles where
    sufficient peer companies are available. Smaller categories
    use the overall retail comparison instead.

    Scores are relative comparisons, not guarantees of financial
    health or future investment performance.
    """)

st.caption(
    "The Retail Stock Shop | Financial analysis project"
)
