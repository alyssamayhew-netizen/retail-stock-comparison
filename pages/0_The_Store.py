
import streamlit as st
import pandas as pd

# ==========================================
# PAGE CONFIGURATION
# ==========================================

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
    background: linear-gradient(120deg, #E5EDE1 0%, #F5EBDD 58%, #F4E2E3 100%);
    padding: 30px 32px;
    border: 1px solid #D9E2D4;
    border-radius: 22px;
    margin-bottom: 18px;
    box-shadow: 0 5px 18px rgba(52, 77, 59, 0.06);
}

.store-header h1 {
    color: #344D3B !important;
    font-size: clamp(30px, 4vw, 40px);
    font-weight: 750;
    margin: 5px 0 7px 0;
    letter-spacing: -0.8px;
}

.store-header p {
    color: #526052 !important;
    font-size: 16px;
    margin-bottom: 0;
    line-height: 1.55;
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
    background: linear-gradient(180deg, #526B55 0%, #435B49 100%);
    border-right: 1px solid #405744;
}
section[data-testid="stSidebar"] * {
    color: #FFFDF7;
}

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
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #F1F2E9 !important;
}
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #F7F6EF !important;
}

/* Sidebar text colours are applied to labels and captions only.
   Avoid a blanket rule that can override selected-filter chip text. */

section[data-testid="stSidebar"] label {
    color: #FFFDF7 !important;
    font-weight: 650;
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
    background-color: #344D3B !important;
    color: #FFFFFF !important;
    border: 1px solid #344D3B;
    border-radius: 8px;
}

.stButton button p,
.stButton button span {
    color: #FFFFFF !important;
}

.stButton button:hover {
    background-color: #526B55 !important;
    color: #FFFFFF !important;
    border-color: #526B55;
}

.stButton button:hover p,
.stButton button:hover span {
    color: #FFFFFF !important;
}

/* CAPTIONS */
.stCaption, [data-testid="stCaptionContainer"] {
    color: #657064 !important;
}


/* STRIPED AWNING BUILT INTO THE SHOP HEADER. */
.store-awning {
    display: flex;
    height: 27px;
    overflow: hidden;
    border: 1px solid #D4DCCF;
    border-radius: 9px;
    margin: -12px -12px 18px -12px;
    box-shadow: 0 2px 5px rgba(52,77,59,0.06);
}
.store-awning span {
    flex: 1;
    background: repeating-linear-gradient(
        90deg,
        #526B55 0 34px,
        #F8F4E9 34px 68px
    );
    border-right: 1px solid rgba(255,255,255,0.45);
}
.store-awning span:last-child { border-right: 0; }
.store-header {
    border-radius: 22px;
}

/* FRIENDLY STORE DETAILS */
.aisle-guide {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
    margin: 8px 0 22px 0;
}
.aisle-card {
    background: linear-gradient(180deg, #FFFFFF 0%, #FCFBF7 100%);
    border: 1px solid #E4E0D4;
    border-radius: 15px;
    padding: 14px 16px;
    min-height: 92px;
    box-shadow: 0 3px 12px rgba(52, 77, 59, 0.035);
    position: relative;
    overflow: hidden;
    box-shadow: 0 4px 0 #E8E1D4, 0 6px 12px rgba(52,77,59,0.045);
    position: relative;
}
.aisle-card::before {
    content: "";
    display: block;
    height: 4px;
    margin: -14px -16px 12px -16px;
    background: linear-gradient(90deg, #A8B99F, #E7D8C5, #E8CFCF);
}
.aisle-card .aisle-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    margin-bottom: 6px;
    width: 36px;
    height: 34px;
    background: #F1F4EC;
    border-radius: 10px;
}
.aisle-card:nth-child(2) .aisle-icon { background: #F8EFE7; }
.aisle-card:nth-child(3) .aisle-icon { background: #F7EEEE; }
.aisle-card strong {
    display: block;
    color: #344D3B;
    font-size: 14px;
    margin-bottom: 3px;
}
.aisle-card span {
    color: #657064;
    font-size: 12px;
    line-height: 1.4;
}
.aisle-card strong .aisle-tag {
    display: inline-block;
    float: right;
    color: #526B55;
    background: #EAF0E6;
    border: 1px solid #D9E2D4;
    border-radius: 5px;
    padding: 2px 6px;
    font-size: 9px;
    letter-spacing: .8px;
    font-weight: 800;
}
.section-label {
    color: #526052 !important;
    font-size: 12px;
    font-weight: 750;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}
@media (max-width: 700px) {
    .aisle-guide { grid-template-columns: 1fr; }
}


/* SHOP-FLOOR BACKDROP: apply to Streamlit's visible page surface. */
.stApp,
[data-testid="stAppViewContainer"],
section.main {
    background-color: #FAF8F2 !important;
    background-image:
        radial-gradient(ellipse at 8% 12%, rgba(229, 237, 225, 0.92) 0, rgba(229, 237, 225, 0) 31%),
        radial-gradient(ellipse at 94% 34%, rgba(244, 226, 227, 0.72) 0, rgba(244, 226, 227, 0) 29%),
        repeating-linear-gradient(90deg, rgba(82, 107, 85, 0.045) 0, rgba(82, 107, 85, 0.045) 2px, transparent 2px, transparent 118px);
    background-attachment: fixed;
}
.main .block-container { position: relative; }
.store-header, .aisle-guide, div[data-testid="stDataFrame"],
div[data-testid="stMetric"], div[data-testid="stExpander"] {
    position: relative;
    z-index: 1;
}


/* A faint shopping-bag watermark adds a little storefront personality. */
.main .block-container::after {
    content: "🛍️";
    position: fixed;
    right: 3vw;
    bottom: 3vh;
    font-size: 150px;
    opacity: 0.035;
    pointer-events: none;
    z-index: 0;
    transform: rotate(-12deg);
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# STORE HEADER
# ==========================================

st.markdown("""
<div class="store-header">
    <div class="store-awning" aria-hidden="true">
        <span></span><span></span><span></span><span></span>
        <span></span><span></span><span></span><span></span>
    </div>
    <div class="section-label">THE RETAIL STOCK SHOP</div>
    <h1>🛍️ Welcome to the Stock Shop</h1>
    <p>Browse, compare and discover retail companies
    through financial analysis.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="aisle-guide">
  <div class="aisle-card"><div class="aisle-icon">🛍️</div><strong>1. Browse the aisles <span class="aisle-tag">SHOP</span></strong><span>Search or filter companies by country, retail category and rating.</span></div>
  <div class="aisle-card"><div class="aisle-icon">🏷️</div><strong>2. Compare the shelves <span class="aisle-tag">FINDS</span></strong><span>Sort the list and select a company to explore its scores.</span></div>
  <div class="aisle-card"><div class="aisle-icon">🪞</div><strong>3. Try the Fitting Room <span class="aisle-tag">TRY ON</span></strong><span>Explore a hypothetical investment using historical prices.</span></div>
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
    "Below Average",
    "Not Rated"
]

selected_ratings = st.sidebar.multiselect(
    "⭐ Overall rating",
    ratings,
    default=ratings
)

st.sidebar.divider()

# ==========================================
# CUSTOMIZE THE SCORING MODEL
# ==========================================

st.sidebar.subheader("⚙️ Customize Your Analysis")
st.sidebar.caption(
    "Choose which formulas contribute to scores, adjust their importance, and filter by financial results."
)

formula_options = {
    "Risk": [
        ("NWC / Total Assets", "NWC / Total Assets Score", "NWC / Total Assets Overall Score", 0.10),
        ("STA", "STA Score", "STA Overall Score", 0.15),
        ("SNOA", "SNOA Score", "SNOA Overall Score", 0.15),
        ("CFOA", "CFOA Score", "CFOA Overall Score", 0.25),
        ("Altman Z", "Altman Z Score", "Altman Z Overall Score", 0.35),
    ],
    "Valuation": [
        ("Book-to-Market (BM)", "BM Score", "BM Overall Score", 0.50),
        ("Earnings Yield", "Earnings Yield Score", "Earnings Yield Overall Score", 0.50),
    ],
    "Quality": [
        ("Return on Capital (ROC)", "ROC Score", "ROC Overall Score", 0.40),
        ("Margin Stability (MS)", "MS Score", "MS Overall Score", 0.30),
        ("Margin Growth (MG)", "MG Score", "MG Overall Score", 0.30),
    ],
}

formula_filter_options = {
    "Risk": [
        ("NWC / Total Assets", "NWC / Total Assets"),
        ("STA", "STA"),
        ("SNOA", "SNOA"),
        ("CFOA", "CFOA"),
        ("Altman Z", "Altman Z"),
    ],
    "Valuation": [
        ("Book-to-Market (BM)", "BM"),
        ("Earnings Yield", "Earnings Yield"),
    ],
    "Quality": [
        ("Return on Capital (ROC)", "ROC"),
        ("Margin Stability (MS)", "MS"),
        ("Margin Growth (MG)", "MG"),
    ],
}

def reset_customization():
    for group_formulas in formula_options.values():
        for formula_name, _, _, _ in group_formulas:
            st.session_state[f"formula_{formula_name}"] = True
    for group_formulas in formula_options.values():
        for formula_name, _, _, default_weight in group_formulas:
            st.session_state[f"weight_{formula_name}"] = int(round(default_weight * 100))
    for group_formulas in formula_filter_options.values():
        for formula_name, value_column in group_formulas:
            values = pd.to_numeric(df[value_column], errors="coerce").dropna()
            if not values.empty:
                st.session_state[f"filter_min_{value_column}"] = float(values.min())
                st.session_state[f"filter_max_{value_column}"] = float(values.max())

selected_formulas = {}
with st.sidebar.expander("🧮 Choose formulas for scoring", expanded=False):
    st.caption("Unselected formulas won't contribute to the category or overall scores.")
    for group, formulas in formula_options.items():
        st.markdown(f"**{group}**")
        for formula_name, _, _, _ in formulas:
            selected_formulas[formula_name] = st.checkbox(
                formula_name,
                value=True,
                key=f"formula_{formula_name}"
            )

formula_weight_values = {}
with st.sidebar.expander("⚖️ Adjust formula weights", expanded=False):
    st.caption(
        "Set each formula's relative importance from 0 to 100. "
        "The active weights are automatically converted into percentages "
        "that add up to 100% within each category."
    )
    for group, formulas in formula_options.items():
        st.markdown(f"**{group}**")
        active_weight_total = sum(
            st.session_state.get(f"weight_{formula_name}", int(round(default_weight * 100)))
            for formula_name, _, _, default_weight in formulas
            if selected_formulas[formula_name]
        )
        for formula_name, _, _, default_weight in formulas:
            raw_weight = st.slider(
                formula_name,
                min_value=0,
                max_value=100,
                value=int(round(default_weight * 100)),
                step=1,
                key=f"weight_{formula_name}",
                disabled=not selected_formulas[formula_name]
            )
            formula_weight_values[formula_name] = raw_weight
            if selected_formulas[formula_name] and active_weight_total > 0:
                effective_weight = raw_weight / active_weight_total * 100
                st.caption(f"Effective weight: {effective_weight:.1f}%")
            elif selected_formulas[formula_name]:
                st.caption("Effective weight: 0% (all active weights are zero)")

formula_ranges = {}
with st.sidebar.expander("🎚️ Filter by formula values", expanded=False):
    st.caption(
        "Set a minimum and maximum actual financial result. "
        "Companies outside any selected range will be hidden. "
        "Values are shown in the dataset's original units (ratios are decimals)."
    )
    for group, formulas in formula_filter_options.items():
        st.markdown(f"**{group}**")
        for formula_name, value_column in formulas:
            values = pd.to_numeric(df[value_column], errors="coerce").dropna()
            if values.empty:
                continue
            default_min = float(values.min())
            default_max = float(values.max())
            span = default_max - default_min
            step = max(span / 100, 0.0001)
            col_min, col_max = st.columns(2)
            with col_min:
                min_value = st.number_input(
                    f"{formula_name} min",
                    value=default_min,
                    step=step,
                    format="%.4f",
                    key=f"filter_min_{value_column}"
                )
            with col_max:
                max_value = st.number_input(
                    f"{formula_name} max",
                    value=default_max,
                    step=step,
                    format="%.4f",
                    key=f"filter_max_{value_column}"
                )
            formula_ranges[value_column] = (min_value, max_value, default_min, default_max)

st.sidebar.button(
    "↩️ Reset customization to defaults",
    use_container_width=True,
    on_click=reset_customization
)

st.sidebar.divider()


# ==========================================
# RECALCULATE SCORES USING SELECTED FORMULAS
# ==========================================

customized_df = df.copy()
category_sizes = customized_df["Category_Universe"].map(
    customized_df["Category_Universe"].value_counts()
)

for group, formulas in formula_options.items():
    formula_values = []
    formula_weights = []
    formula_counts = []

    active_weight_total = sum(
        formula_weight_values[formula_name]
        for formula_name, _, _, _ in formulas
        if selected_formulas[formula_name]
    )

    for formula_name, category_score_column, overall_score_column, _ in formulas:
        if not selected_formulas[formula_name]:
            continue

        # Normalize the user's active weights so each category totals 100%.
        raw_weight = formula_weight_values[formula_name]
        weight = raw_weight / active_weight_total if active_weight_total > 0 else 0
        if weight == 0:
            continue

        # Small peer groups use the overall-retail percentile, matching
        # the original scoring approach.
        score_values = customized_df[category_score_column].where(
            category_sizes >= 5,
            customized_df[overall_score_column]
        )
        score_values = pd.to_numeric(score_values, errors="coerce")
        formula_values.append(score_values.fillna(0) * weight)
        formula_weights.append(score_values.notna().astype(float) * weight)
        formula_counts.append(score_values.notna().astype(int))

    score_column = f"{group} Score"
    count_column = f"{group} Formula Count"

    if formula_values:
        weighted_total = sum(formula_values)
        available_weight = sum(formula_weights)
        customized_df[score_column] = (
            weighted_total / available_weight.where(available_weight != 0)
        )
        customized_df[count_column] = sum(formula_counts)
    else:
        customized_df[score_column] = pd.NA
        customized_df[count_column] = 0

customized_df["Eligible Categories"] = customized_df[
    ["Risk Score", "Valuation Score", "Quality Score"]
].notna().sum(axis=1)

customized_df["Overall Score"] = customized_df[
    ["Risk Score", "Valuation Score", "Quality Score"]
].mean(axis=1, skipna=True)

def assign_rating(score):
    if pd.isna(score):
        return "Not Rated"
    if score >= 80:
        return "Excellent"
    if score >= 70:
        return "Strong"
    if score >= 60:
        return "Above Average"
    if score >= 50:
        return "Average"
    return "Below Average"

customized_df["Overall Rating"] = customized_df["Overall Score"].apply(assign_rating)
customized_df["Overall Rank"] = (
    customized_df["Overall Score"].rank(method="min", ascending=False).astype("Int64")
)

# ==========================================
# SUMMARY METRICS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🏬 Companies", len(df))

with col2:
    st.metric("🌎 Countries", df["Country"].nunique())

with col3:
    st.metric("🛒 Retail Categories", df["Category_Universe"].nunique())

with col4:
    st.metric(
        "⭐ Average Score",
        f"{customized_df['Overall Score'].mean():.1f}"
    )

st.divider()

# ==========================================
# FILTER COMPANY DATA
# ==========================================

filtered = customized_df.copy()

for value_column, (min_value, max_value, default_min, default_max) in formula_ranges.items():
    # Leave the full-universe default untouched, so companies with missing
    # values are not excluded unless the user actively narrows this range.
    if min_value > max_value:
        st.sidebar.error(f"{value_column}: minimum cannot exceed maximum.")
        filtered = filtered.iloc[0:0]
        break
    if min_value > default_min or max_value < default_max:
        numeric_values = pd.to_numeric(filtered[value_column], errors="coerce")
        filtered = filtered[
            numeric_values.notna()
            & numeric_values.between(min_value, max_value, inclusive="both")
        ]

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


@st.dialog("Company details", width="large")
def show_company_details(company):
    st.markdown(f"### {company['Company']} · {company['Ticker']}")
    st.caption(f"{company['Country']}  |  {company['Category_Universe']}")

    top1, top2, top3, top4 = st.columns(4)
    with top1:
        st.metric("Overall rank", f"#{int(company['Overall Rank'])}" if pd.notna(company["Overall Rank"]) else "—")
    with top2:
        st.metric("Overall score", f"{company['Overall Score']:.2f}" if pd.notna(company["Overall Score"]) else "—")
    with top3:
        st.metric("Rating", str(company["Overall Rating"]))
    with top4:
        st.metric("Eligible categories", f"{int(company['Eligible Categories'])}/3")

    score1, score2, score3 = st.columns(3)
    with score1:
        st.metric("🌿 Risk", f"{company['Risk Score']:.1f}" if pd.notna(company["Risk Score"]) else "—")
        st.caption(f"{int(company['Risk Formula Count'])} selected formulas available")
    with score2:
        st.metric("🏷️ Valuation", f"{company['Valuation Score']:.1f}" if pd.notna(company["Valuation Score"]) else "—")
        st.caption(f"{int(company['Valuation Formula Count'])} selected formulas available")
    with score3:
        st.metric("✨ Quality", f"{company['Quality Score']:.1f}" if pd.notna(company["Quality Score"]) else "—")
        st.caption(f"{int(company['Quality Formula Count'])} selected formulas available")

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
            score_display = "Not available" if pd.isna(formula_score) else f"{formula_score:.1f}"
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
        st.dataframe(formula_detail_table(company, risk_formulas), use_container_width=True, hide_index=True)
        st.caption(
            f"CFOA history available: {company['CFOA Years']:.0f} years"
            if pd.notna(company["CFOA Years"]) else "CFOA history: Not available"
        )
    with st.expander("🏷️ Valuation formulas", expanded=True):
        st.dataframe(formula_detail_table(company, valuation_formulas), use_container_width=True, hide_index=True)
    with st.expander("✨ Quality formulas", expanded=True):
        st.dataframe(formula_detail_table(company, quality_formulas), use_container_width=True, hide_index=True)
        st.caption(
            f"Margin history available: {company['Margin Years']:.0f} years"
            if pd.notna(company["Margin Years"]) else "Margin history: Not available"
        )

    st.caption(
        "Financial results are shown as recorded in the dataset. Relative scores "
        "are percentile-based comparison scores, not investment returns."
    )


# ==========================================
# STOCK SHOP PICKS
# ==========================================

# Recommendations are generated from the live customized scores and current filters.
# Require at least two of the three category scores to be available.
recommendation_df = filtered.copy()
recommendation_df["Recommendation"] = "Insufficient data"
enough_data = recommendation_df["Eligible Categories"] >= 2
recommendation_df.loc[
    enough_data & (recommendation_df["Overall Score"] >= 70),
    "Recommendation"
] = "BUY"
recommendation_df.loc[
    enough_data
    & (recommendation_df["Overall Score"] >= 45)
    & (recommendation_df["Overall Score"] < 70),
    "Recommendation"
] = "HOLD"
recommendation_df.loc[
    enough_data & (recommendation_df["Overall Score"] < 45),
    "Recommendation"
] = "SELL"

st.subheader("🛍️ Stock Shop Picks")
st.caption(
    "Model-generated signals based on the current Risk, Valuation and Quality scores. "
    "These update when you change your analysis settings or filters. They are screening labels from this model, not personal investment advice."
)

buy_count = int((recommendation_df["Recommendation"] == "BUY").sum())
hold_count = int((recommendation_df["Recommendation"] == "HOLD").sum())
sell_count = int((recommendation_df["Recommendation"] == "SELL").sum())
insufficient_count = int((recommendation_df["Recommendation"] == "Insufficient data").sum())

pick1, pick2, pick3 = st.columns(3)
with pick1:
    st.metric("🟢 BUY", buy_count)
with pick2:
    st.metric("🟡 HOLD", hold_count)
with pick3:
    st.metric("🔴 SELL", sell_count)

buy_picks = recommendation_df[
    recommendation_df["Recommendation"] == "BUY"
].sort_values("Overall Score", ascending=False).head(5)
sell_picks = recommendation_df[
    recommendation_df["Recommendation"] == "SELL"
].sort_values("Overall Score", ascending=True).head(5)

pick_left, pick_right = st.columns(2)
with pick_left:
    st.markdown("**🌱 Top BUY signals**")
    if buy_picks.empty:
        st.caption("No companies currently meet the BUY threshold.")
    else:
        buy_event = st.dataframe(
            buy_picks[["Company", "Ticker", "Overall Score", "Overall Rating"]].rename(
                columns={"Overall Score": "Score", "Overall Rating": "Rating"}
            ),
            use_container_width=True,
            hide_index=True,
            on_select="rerun",
            selection_mode="single-row",
            key="buy_recommendations"
        )
        if buy_event.selection.rows:
            show_company_details(buy_picks.iloc[buy_event.selection.rows[0]])
with pick_right:
    st.markdown("**🔎 Lowest-scoring SELL signals**")
    if sell_picks.empty:
        st.caption("No companies currently meet the SELL threshold.")
    else:
        sell_event = st.dataframe(
            sell_picks[["Company", "Ticker", "Overall Score", "Overall Rating"]].rename(
                columns={"Overall Score": "Score", "Overall Rating": "Rating"}
            ),
            use_container_width=True,
            hide_index=True,
            on_select="rerun",
            selection_mode="single-row",
            key="sell_recommendations"
        )
        if sell_event.selection.rows:
            show_company_details(sell_picks.iloc[sell_event.selection.rows[0]])

if insufficient_count:
    st.caption(
        f"{insufficient_count} compan{'y' if insufficient_count == 1 else 'ies'} "
        "didn't have enough available category scores for a recommendation."
    )

with st.expander("How are BUY, HOLD and SELL determined?"):
    st.markdown(
        "- **BUY:** Overall Score of 70 or higher\n"
        "- **HOLD:** Overall Score from 45 to below 70\n"
        "- **SELL:** Overall Score below 45\n\n"
        "A company must have at least two of its three category scores available. "
        "These are screening signals from this scoring model, not predictions or "
        "personalized investment advice."
    )

st.divider()

# ==========================================
# LEADERBOARD
# ==========================================

st.subheader("🏆 The Main Storefront")
st.caption(
    "Explore the retail companies ranked by their combined "
    "Risk, Valuation and Quality scores."
)

sort_options = {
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

ascending = False

filtered = filtered.sort_values(
    sort_column,
    ascending=ascending
)

st.write(f"🛍️ Showing **{len(filtered)} companies**")
st.caption("Tip: Select any row to open its company details. Higher scores indicate stronger relative results within this model.")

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

# Carry the live model recommendation into the storefront so each company
# can be identified at a glance. The row tint mirrors the store-header palette.
signal_by_ticker = recommendation_df.set_index("Ticker")["Recommendation"]
leaderboard["Model Signal"] = leaderboard["Ticker"].map(signal_by_ticker)

def style_signal_rows(row):
    signal = row.get("Model Signal")
    backgrounds = {
        "BUY": "#E5EDE1",              # soft sage
        "HOLD": "#F5EBDD",             # warm cream
        "SELL": "#F4E2E3",             # soft blush
        "Insufficient data": "#F1F0EB"
    }
    background = backgrounds.get(signal, "#FFFFFF")
    return [f"background-color: {background}; color: #343B35"] * len(row)

styled_leaderboard = leaderboard.style.apply(style_signal_rows, axis=1)

selection_event = st.dataframe(
    styled_leaderboard,
    use_container_width=True,
    hide_index=True,
    on_select="rerun",
    selection_mode="single-row",
    key="company_leaderboard",
    column_config={
        "Overall Rank": st.column_config.NumberColumn("Rank", format="%d"),
        "Risk Score": st.column_config.NumberColumn("Risk", format="%.1f"),
        "Valuation Score": st.column_config.NumberColumn("Valuation", format="%.1f"),
        "Quality Score": st.column_config.NumberColumn("Quality", format="%.1f"),
        "Overall Score": st.column_config.NumberColumn("Overall Score", format="%.2f"),
        "Model Signal": st.column_config.TextColumn("Model Signal")
    }
)

if selection_event.selection.rows:
    selected_row_number = selection_event.selection.rows[0]
    selected_ticker = str(leaderboard.iloc[selected_row_number]["Ticker"])
    selected_company = customized_df.loc[customized_df["Ticker"].astype(str) == selected_ticker].iloc[0]
    show_company_details(selected_company)



# ==========================================
# SCORING EXPLANATION
# ==========================================

st.divider()

with st.expander("ℹ️ How does the scoring system work?"):

    st.markdown("""
    Each company receives three main scores:

    - **Risk:** Measures financial risk and strength. A higher Risk Score
      means a stronger financial risk profile.
    - **Valuation:** Compares how attractively a company is valued.
    - **Quality:** Measures aspects of profitability and consistency.

    The overall score combines the three categories equally:

    - Risk: 33.33%
    - Valuation: 33.33%
    - Quality: 33.33%

    Formula scores use retail-industry percentiles where
    sufficient peer companies are available. Smaller categories
    use the overall retail comparison instead.

    Formula weights can be adjusted in the sidebar. Active weights
    are automatically normalized to total 100% within each category.

    Scores are relative comparisons, not guarantees of financial
    health or future investment performance.
    """)

st.caption(
    "The Retail Stock Shop | Financial analysis project"
)
