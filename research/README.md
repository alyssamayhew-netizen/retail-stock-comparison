# Historical retail-stock research diagnostics

This folder is intentionally separate from the live Streamlit app. The current research branch is validating whether a small, fixed-universe retrospective test can be built from defensible point-in-time data. No research code here is connected to the live Store or Fitting Room.

## Latest backtesting deliverables (December 10, 2026)

The Back Office now presents two complementary research views:

1. **Six-company factor-strategy pilot:** WMT, TGT, HD, LOW, COST and AZO, ranked at four July 1 snapshots (2022–2025) using the reconstructed Risk, Valuation, Quality and Overall scores. The top-three baskets are compared with SPY over the following year. See [MULTI_SNAPSHOT_STRATEGY_COMPARISON.md](MULTI_SNAPSHOT_STRATEGY_COMPARISON.md) and [MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv](MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv).
2. **Broader 152-company return panel:** 152 additional US companies, with 595 of 608 possible company-period returns across the same four one-year windows. 147 of 152 companies have all four annual observations. This is a company-by-company realized-return backtest plus an equal-weight broad-universe reference; it does **not** reconstruct historical factor rankings for all 152 names.

The broad sample's equal-weight average return versus SPY was:

| Holding period | 152-company sample | SPY |
|---|---:|---:|
| July 2022–July 2023 | +4.47% | +18.31% |
| July 2023–July 2024 | +6.71% | +24.60% |
| July 2024–July 2025 | +4.01% | +14.67% |
| July 2025–July 2026 | +22.67% | +22.08% |

The company-level files and methodology report are in `research/us_152_coverage_audit/`:
- `US_152_COMPANY_BACKTEST_RETURNS.csv` — one row per company and snapshot.
- `US_152_COMPANY_BACKTEST_SUMMARY.csv` — each company's four-period return summary.
- `US_152_UNIVERSE_BACKTEST_SUMMARY.csv` — equal-weight sample and SPY comparison by year.
- `US_152_COMPANY_BACKTEST_RESULTS.md` — coverage, assumptions and limitations.

**Interpretation:** the broad panel is not a factor-ranked strategy. The six-company factor-strategy pilot remains small and exploratory. Both use the current app universe, so survivorship/current-universe bias remains; Yahoo adjusted-close history is unofficial and revisable. Neither analysis establishes predictive power. The research data is displayed in The Back Office only; the live Store and Fitting Room remain unchanged.

## Current pilot

- 19 US companies already present in the live app's current universe.
- Annual July 1 snapshots from 2018 through 2025, with approximately 12-month forward measurement periods.
- The first SEC data-plumbing sample is WMT, TGT, COST, HD, LOW, and AZO.
- The current SEC coverage utility checks candidate standard US-GAAP facts, only in USD, and preserves the filing date, period, accession, taxonomy, unit, and raw value for review.
- The pilot is not a survivorship-free historical market universe. Do not describe its results as a formal market-wide backtest.

## Historical financial data source: SEC bulk Financial Statement Data Sets

The research pipeline now uses the SEC's downloadable quarterly Financial Statement Data Sets rather than automated Company Facts API requests. The archives are public ZIP downloads; download them manually in a browser from the [official SEC dataset page](https://www.sec.gov/dera/data/financial-statement-data-sets.html). No API key, account, or personal email is needed for a normal browser download. Do not run the legacy Company Facts API script for this project.

The SEC describes these files as numeric information from primary financial statements, presented as filed. Each quarterly archive contains the submissions for its data cutoff period; combine the relevant quarterly archives to build a historical snapshot. The ZIP contains tab-delimited SUB, NUM, TAG, and PRE tables. See the [SEC data dictionary](https://www.sec.gov/files/financial-statement-data-sets.pdf).

`research/sec_bulk_dataset_audit.py` reads downloaded ZIPs locally, matches the six-company pilot by reviewed legal-name aliases, and emits issuer-mapping and candidate-fact-coverage CSVs. It does not contact the SEC, calculate formulas, or claim the candidate tags are equivalent to Yahoo-derived app inputs.

Example after downloading the relevant quarterly ZIPs:

```bash
python research/sec_bulk_dataset_audit.py /path/to/2024q3.zip /path/to/2024q4.zip /path/to/2025q1.zip /path/to/2025q2.zip
```

Outputs are written to `research/sec_bulk_audit/`. Start with the July 1, 2025 snapshot and the six-company data-plumbing sample before attempting the full 2018–2025 window. The ZIPs are broad market-wide archives, so even a six-company audit requires downloading whole quarterly files. Check the archive's filing-date coverage before interpreting a missing fact as a company-level omission.

The older `research/sec_pilot_coverage.py` and `research/sec_fact_selection.py` files are retained for reproducibility of earlier experiments only; they require an identifying SEC User-Agent email and are not part of the current no-email workflow.

See [HISTORICAL_FORMULA_INPUT_AUDIT.md](HISTORICAL_FORMULA_INPUT_AUDIT.md) for formula requirements and limitations.

## Important limits

- The SEC/XBRL portion is a **tag-coverage diagnostic**. The separate 152-company Yahoo panel is a company-level return backtest, not a factor-ranked strategy backtest.
- Candidate XBRL tags are not silently treated as interchangeable. In particular, operating income is only a possible EBIT proxy; Yahoo Finance's EBIT and Invested Capital definitions have not yet been reconciled to SEC facts.
- The SEC Company Facts API includes standard-taxonomy facts, not every company-specific extension or dimensional disclosure. Missing tags do not prove a company failed to report the item.
- Filing date is used as the availability date in this first diagnostic. For an actual trading simulation, filings accepted after market close should only become tradable on the next session.
- A current-issuer sample does not solve survivorship bias. A defensible full backtest still needs historical universe membership and usable delisted-security return data.
- The Back Office displays the research outputs separately. Do not feed historical research values into the live Store or Fitting Room.

Official API documentation: https://www.sec.gov/search-filings/edgar-application-programming-interfaces-apis


## Offline tests

The filtering rules can be tested without contacting the SEC:

```bash
python -m unittest discover -s research/tests
```

These tests check that facts filed after the as-of date are excluded, quarterly filings are excluded from this annual-only diagnostic, and fiscal period-end dates remain distinct from filing dates.


## Wiki Prices archive audit

If a local copy of the Wiki Prices Parquet archive becomes available, inspect it before using it:

```bash
pip install pandas pyarrow
python research/wiki_prices_audit.py /path/to/wiki_prices.parquet
```

The audit reports the actual columns, row count, symbol count, date range, duplicate symbol/date rows, missing close values, and whether recognizable dividend and split fields are present. It does not download the archive or certify its completeness. A missing corporate-action field is a stop sign for total-return claims, not something to fill in by assumption.

Offline audit tests are included in `research/tests/test_wiki_prices_audit.py`. They require pandas.


## Historical SEC filing inventory

The SEC master index parser can turn a downloaded SEC `master.idx` file into a dated list of annual filings:

```bash
python research/sec_filing_index.py --input /path/to/master.idx
```

Or download a specific index directly (with an identifying contact email):

```bash
python research/sec_filing_index.py \
  --url https://www.sec.gov/Archives/edgar/full-index/2020/QTR1/master.idx \
  --user-agent "Your Name your.email@example.com"
```

The output preserves CIK, company name, form, filing date, and SEC filing path. SEC filing indexes are available from 1994Q3 onward. This creates a historical annual-filer inventory, **not** a historical ticker table or retail-company classification. The next validation step is to obtain SIC/industry evidence from the filings and carefully connect historical price symbols to issuer CIKs.


## Historical retail-company universe from SEC filing headers

A stronger route for historical retail classification is the University of Notre Dame's **10-X Header Data (1993-2025)**. Its CSV contains more than 1.4 million filing-header records, including filing date, form, issuer CIK, company name, SIC classification, and former company names. Dataset page: https://sraf.nd.edu/sec-edgar-data/10-x-header-data/

After obtaining the CSV, build a candidate retail annual-filer inventory:

```bash
pip install pandas
python research/sec_retail_universe.py /path/to/10-X-HeaderData.csv
```

The first-pass SIC filter includes building materials, general merchandise, food stores, automotive, apparel, home furnishings, and miscellaneous retail (SIC 5200-5799 and 5900-5999); it deliberately excludes restaurants (5800-5899). This is a broad starting classification and will need manual review for conglomerates, service businesses, and firms whose SIC changed.

The tool preserves filing-level rows and CIKs rather than collapsing everything into a current-company list. The Notre Dame documentation warns that multi-filer filings can create duplicate observations; the script deduplicates by issuer CIK, accession, and filing date. Historical ticker symbols and listing intervals are still not supplied by this file, so a separate price-symbol-to-CIK identity bridge remains required.


## Backtest Version 1 engine (early scaffold)

```bash
python -m unittest research.tests.test_backtest_v1_engine -v
```

The first small engine accepts three prepared tables: dated point-in-time score
snapshots, adjusted stock prices, and adjusted benchmark prices. It ranks the
four existing strategy scores, selects an equal-weight top-N portfolio at each
annual rebalance date (July 1 by default), and calculates the following
approximately 12-month holding-period return. The configured first rebalance
date determines the month/day repeated in subsequent years.

Expected columns:

- Scores: `ticker`, `available_date`, `overall_score`, `risk_score`, `valuation_score`, `quality_score`.
- Stock prices: `date`, `ticker`, `adjusted_close`.
- Benchmark: `date`, `adjusted_close`.

This is an engine scaffold, not a data source and not yet connected to Streamlit.
It does not establish that the scores are point-in-time or that the price universe
includes delisted securities. Those must be validated upstream. Its maximum
drawdown is measured only at annual checkpoints, so it is not a daily maximum
drawdown statistic. Do not present output as validated investment performance
until the input data and return conventions have been audited.


## MarketParquet recent-year price-file audit

A free MarketParquet daily sample may help validate recent full-market file ingestion. It is **not** a multi-year backtest source and its split-adjusted closes do not include dividends.

After downloading an authorized Parquet file, run:

```bash
pip install pandas pyarrow
python research/marketparquet_audit.py /path/to/stock_daily.parquet
```

The audit checks the observed date/timestamp schema, symbols, `-DELISTED` rows, duplicate symbol/date observations, missing closes, and the presence of dividend/split fields. Provider documentation says daily prices are split-adjusted and dividends are not embedded; a file audit cannot independently certify those adjustments. Do not redistribute raw files or expose extractable OHLCV data in a public app; see the provider's data license.

Offline tests:

```bash
python -m unittest research.tests.test_marketparquet_audit -v
```


## MarketParquet daily price normalization (price-return smoke tests only)

`research/marketparquet_adapter.py` normalizes a list of daily Parquet DataFrames that may span the provider's current `date` schema and legacy `timestamp` schema:

```python
import pandas as pd
from research.marketparquet_adapter import normalize_daily_prices

frames = [pd.read_parquet(path) for path in daily_files]
prices = normalize_daily_prices(frames)
```

It keeps only `Stock` rows when `asset_type` is present, preserves `-DELISTED` suffixes, rejects invalid/duplicate rows, and emits `split_adjusted_close`. It deliberately does **not** rename that field to the engine's `adjusted_close`: the provider documents split-adjusted prices but excludes dividends, so these rows are not total returns and must not be used to publish a dividend-inclusive backtest.

Run the offline adapter tests:

```bash
python -m unittest research.tests.test_marketparquet_adapter -v
```


## MarketParquet dated price-coverage audit

After normalizing daily files, use `research/marketparquet_coverage.py` to compare observed rows with an independently supplied market-session calendar and dated listing windows:

```python
from research.marketparquet_coverage import audit_price_coverage

report = audit_price_coverage(
    prices,
    expected_sessions=us_market_sessions,
    ticker_windows={
        "AAA": ("2025-01-02", "2026-12-04"),
        "BBB-DELISTED": ("2025-01-02", "2025-08-15"),
    },
)
```

The audit reports missing ticker-sessions, per-ticker coverage, and unexpected symbols. Listing windows must come from an independently validated historical security master; they must not be inferred from the first and last observed price rows, because doing so would conceal missing history. The session calendar also needs independent validation. This is a completeness diagnostic, not proof that a security was actually tradable on every supplied date.

Run its offline tests:

```bash
python -m unittest research.tests.test_marketparquet_coverage -v
```


## Dated security identity bridge (conservative prototype)

`research/security_identity.py` normalizes source-verified ticker-to-CIK intervals and resolves a ticker only within its documented effective dates:

```python
from research.security_identity import normalize_identity_intervals, resolve_ticker_at_date

identity = normalize_identity_intervals(source_verified_records)
cik = resolve_ticker_at_date(identity, "OLD", "2014-06-30")
```

The input must include `ticker`, `cik`, `valid_from`, `valid_to`, and `evidence_source`. It preserves ticker reuse across non-overlapping periods, pads CIKs to ten digits, and rejects overlapping assignments to different issuers. A missing match returns `None`; it is not filled from today's ticker list.

This is deliberately a validation layer, not a historical ticker discovery system. The SEC warns that its current ticker/CIK association files are periodically updated and do not guarantee accuracy or scope. Current associations must not be backfilled as historical identity evidence. Each supplied interval still needs a dated filing, exchange notice, or other defensible source.

Run tests:

```bash
python -m unittest research.tests.test_security_identity -v
```


## Historical ticker source assessment

See [HISTORICAL_TICKER_SOURCE_ASSESSMENT.md](HISTORICAL_TICKER_SOURCE_ASSESSMENT.md) for the free-source review and recommended V1 evidence pipeline. The key conclusion is that there is no single verified free historical ticker-to-CIK master file: Alpha Vantage offers point-in-time listing universes from 2010 but not CIK identity history; SEC EDGAR provides authoritative CIKs and dated filings from 1994 but its ticker association files are current-only. The assessment documents the limitations and a conservative hybrid approach.


## Revised historical track-record scope

The project now prioritizes a retrospective historical estimate using only the US companies already in the live app's current universe. See [HISTORICAL_TRACK_RECORD_SCOPE.md](HISTORICAL_TRACK_RECORD_SCOPE.md) for the fixed-universe scope, July 1 annual snapshots, 12-month measurement periods, validation gates, and explicit survivorship-bias disclosure. This replaces the earlier plan to build a broad historical listing universe for the first deliverable; the Alpha Vantage historical listing integration is not required for this narrower experiment.


## Fixed-universe historical track-record pilot

The proposed pilot is documented in [HISTORICAL_TRACK_RECORD_PILOT.md](HISTORICAL_TRACK_RECORD_PILOT.md), with its 19-company sample in [HISTORICAL_TRACK_RECORD_PILOT.csv](HISTORICAL_TRACK_RECORD_PILOT.csv). All sample names are selected from the current app's 158 US companies and span its nine US retail categories.

Before any historical data work, verify that the pilot remains an exact US-only subset of the checked-in live universe:

```bash
python research/validate_historical_pilot.py
```

The validator checks ticker membership and exact company/category/country metadata; it does not claim financial or price-history coverage. Its offline tests run with:

```bash
python -m unittest research.tests.test_validate_historical_pilot -v
```

The first proposed audit window is annual July 1 snapshots from 2018 through 2025, with each period measured through the following July 1. This is a target window, not a promise that every company/formula/year will have sufficient data. The 2025-2026 holding period is complete as of December 6, 2026; a July 2026 snapshot is not yet eligible for a completed 12-month result.

## Historical formula-input audit and point-in-time fact selection

See [HISTORICAL_FORMULA_INPUT_AUDIT.md](HISTORICAL_FORMULA_INPUT_AUDIT.md) for the mapping from current app formulas to historical SEC inputs and the key limitations around historical market capitalization, enterprise value, invested capital, and Yahoo-derived values.

The current offline parser is `research/sec_bulk_dataset_audit.py`. It reads local SEC quarterly ZIP archives, uses the submission filing date to enforce the snapshot cutoff, restricts the initial audit to annual forms and standard USD US-GAAP observations, and preserves accession, filing, acceptance, period, and source archive metadata. It does not calculate scores or performance.

Run its offline tests:

```bash
python -m unittest research.tests.test_sec_bulk_dataset_audit -v
```


## First live adjusted-price pilot (2025-2026)

A GitHub Actions smoke test successfully retrieved Yahoo Finance daily history for WMT, TGT, HD, LOW, COST, AZO, and SPY using `yfinance`. Each symbol returned 259 daily observations and exact adjusted-close observations for July 1, 2025 and July 1, 2026. The committed endpoint observations and calculated adjusted returns are in:

- `YAHOO_PRICE_PILOT_2025_2026.csv`
- `YAHOO_PRICE_PILOT_2025_2026.md`

Returns use the ratio of Yahoo `Adj Close` endpoints (dividend- and split-adjusted); dividend events are diagnostic only and are not added again. The raw `Close` endpoints are also retained for historical market-cap reconstruction; they are split-adjusted but not dividend-adjusted and must be matched to a share count on the same share basis. This is a successful retrieval/calculation smoke test, not independent source verification or a strategy backtest. Yahoo is unofficial and may revise historical data. The six-company sample is survivor/current-universe biased. Do not treat these returns as strategy performance or as evidence that the scoring model selected these stocks.

The script used for the live retrieval is `research/run_yahoo_price_smoke_test.py`. The workflow runs it separately from the offline unit tests so temporary Yahoo outages do not make deterministic tests fail. The committed result artifact is checked by:

```bash
python -m unittest research.tests.test_yahoo_price_pilot -v
```


## First company-level July 1, 2025 input reconstruction

The first company-specific historical formula audit is available in [WMT_2025_SNAPSHOT_FORMULA_AUDIT.md](WMT_2025_SNAPSHOT_FORMULA_AUDIT.md), with raw four-year financial inputs in `WMT_2025_ANNUAL_INPUTS.csv` and point-in-time market/balance-sheet inputs in `WMT_2025_SNAPSHOT_INPUTS.csv`.

This is an input reconstruction for Walmart only, not a six-company scorecard or a backtest result. NWC/TA and STA reconcile to the previously manually verified SEC input file. Four-year CFOA, MS, and MG have been calculated from filed annual statements but still require exact notebook/Yahoo definition reconciliation. SNOA, BM, Earnings Yield, and ROC are explicitly marked as candidates until the debt, EBIT, and invested-capital definitions are reconciled. No scores or recommendations are produced.

The calculation regression tests are in `research/tests/test_wmt_2025_snapshot_inputs.py`.
