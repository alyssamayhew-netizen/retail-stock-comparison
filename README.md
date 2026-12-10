# The Retail Stock Shop 🛍️

A Streamlit-based financial analysis project for browsing, comparing, and exploring publicly traded retail companies. The app presents company-level financial scores, model-generated BUY / HOLD / SELL signals, historical price comparisons, and exploratory portfolio research in a boutique-inspired interface.

**Live app:** https://retail-stock-comparison-6ia4dm4rnvp3uxx6amnm2n.streamlit.app/  
**Source code:** https://github.com/alyssamayhew-netizen/retail-stock-comparison

## App sections

### 1. The Store
Browse the retail-company universe, search for companies, apply filters, and compare financial scores. Company profiles show Risk, Valuation, and Quality scores alongside the underlying formula information.

The scoring model groups ten financial measures into three categories:

| Category | Measures | Default weights within category |
|---|---|---|
| **Risk** | NWC / Total Assets, STA, SNOA, CFOA, Altman Z | 10%, 15%, 15%, 25%, 35% |
| **Valuation** | Book-to-Market (BM), Earnings Yield | 50%, 50% |
| **Quality** | Return on Capital (ROC), Margin Stability (MS), Margin Growth (MG) | 40%, 30%, 30% |

The three category scores are equally weighted in the default Overall Score. Formula selections and weights can be adjusted in the app. Scores are relative comparisons within the available company universe; they are not guarantees of financial health or future performance.

The Store also displays model-generated BUY, HOLD, and SELL signals. These are outputs of the app's scoring rules, not personalized investment recommendations.

### 2. The Fitting Room
Compare the historical adjusted-price performance of one or two selected companies and explore how a hypothetical starting investment would have changed over the selected historical period.

The page also illustrates potential outcomes using historical annualized volatility. These scenarios are simplified illustrations—not forecasts, guarantees, confidence intervals, or probabilities. Actual investment results can fall outside the displayed range.

Historical market-price data is retrieved using [Yahoo Finance](https://finance.yahoo.com/) through the `yfinance` Python package. Data availability, adjustments, and retrieved histories may change.

### 3. The Back Office
Explore three separate research views:

- **Full Model Results:** Historical results for the complete ten-factor scoring model using a six-company sample across four annual snapshots. This is a limited sample, not a full-universe historical backtest.
- **Two-Factor Results:** A separate historical strategy study using only NWC / Total Assets and STA, with a 140-company result set. It is distinct from the Store's full ten-factor model.
- **Historical Stock Returns:** Individual-company stock return records across four July-to-July periods. These are stock-return records, not returns from a factor-selected portfolio.

The research pages identify the sample sizes, comparison periods, and relevant limitations alongside the results. Some historical return observations are intentionally withheld where historical security or ticker identity could not be resolved confidently.

## Methodology and limitations

- Financial scores are based on the accounting measures and scoring rules implemented in the project. Formula weights can be changed in the Store.
- Scores are relative to the comparison universe and available data; they should not be interpreted as absolute measures of value or safety.
- The full ten-factor historical results cover **six companies**, not the entire Store universe.
- The two-factor study is a separate analysis with a different model and sample. Its results should not be presented as results from the ten-factor model.
- Historical research has limitations, including sample size, survivorship and historical-data constraints, data revisions, and the assumptions described within the app.
- Historical performance does not predict or guarantee future results.

This project is for educational and exploratory financial analysis only. It is not investment advice.

## Run locally

### Requirements
- Python 3.10 or later recommended
- The packages listed in `requirements.txt`

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/alyssamayhew-netizen/retail-stock-comparison.git
   cd retail-stock-comparison
   ```

2. (Optional but recommended) Create and activate a virtual environment:

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows**
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app from the repository's root directory:

   ```bash
   streamlit run app.py
   ```

Streamlit will provide a local URL in the terminal, usually http://localhost:8501.

## Project structure

```text
.
├── app.py
├── retail_company_scores.csv
├── requirements.txt
├── pages/
│   ├── 0_The_Store.py
│   ├── 1_The_Fitting_Room.py
│   └── 2_The_Back_Office.py
├── research/
│   └── historical research datasets and supporting files
└── .streamlit/
    └── config.toml
```

The research page reads its supporting historical research files from the `research/` directory. Keep the data files and folder structure intact when running or deploying the app.
