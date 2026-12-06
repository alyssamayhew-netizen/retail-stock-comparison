# Historical retail-stock research diagnostics

This folder is intentionally separate from the live Streamlit app. The current research branch is validating whether a small, fixed-universe retrospective test can be built from defensible point-in-time data. No research code here is connected to the live Store or Fitting Room.

## Current pilot

- 19 US companies already present in the live app's current universe.
- Annual July 1 snapshots from 2018 through 2025, with approximately 12-month forward measurement periods.
- The first SEC data-plumbing sample is WMT, TGT, COST, HD, LOW, and AZO.
- The current SEC coverage utility checks candidate standard US-GAAP facts, only in USD, and preserves the filing date, period, accession, taxonomy, unit, and raw value for review.
- The pilot is not a survivorship-free historical market universe. Do not describe its results as a formal market-wide backtest.

## SEC Company Facts pilot audit

Python 3.9+; no extra packages are required. The SEC endpoint is public and does not require an API key, but requests must include an identifying User-Agent with a contact email.

```bash
export SEC_USER_AGENT="Research Project contact@example.com"
python research/sec_pilot_coverage.py
```

The placeholder above must be replaced with a real contact email. The script writes issuer mapping and candidate fact-coverage CSVs to `research/sec_pilot_audit/`. Review issuer names and selected facts before using any value in a formula. The tool does not calculate scores or performance.

See [HISTORICAL_FORMULA_INPUT_AUDIT.md](HISTORICAL_FORMULA_INPUT_AUDIT.md) for the formula-by-formula data requirements and limitations.

## Important limits

- This is a **tag-coverage diagnostic**, not a completed or validated backtest.
- Candidate XBRL tags are not silently treated as interchangeable. In particular, operating income is only a possible EBIT proxy; Yahoo Finance's EBIT and Invested Capital definitions have not yet been reconciled to SEC facts.
- The SEC Company Facts API includes standard-taxonomy facts, not every company-specific extension or dimensional disclosure. Missing tags do not prove a company failed to report the item.
- Filing date is used as the availability date in this first diagnostic. For an actual trading simulation, filings accepted after market close should only become tradable on the next session.
- A current-issuer sample does not solve survivorship bias. A defensible full backtest still needs historical universe membership and usable delisted-security return data.
- Do not connect this diagnostic to the live Store or Fitting Room until its output has been reviewed and the data definitions have been validated.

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

`research/sec_fact_selection.py` selects annual SEC Company Facts observations that were filed and had period ends on/before a selected July 1 snapshot. It rejects quarterly/YTD duration facts, distinguishes instant balance-sheet facts from duration flows, and chooses the latest amendment available by the cutoff. It does not claim that a tag is economically equivalent to the app's input; those definitions still require review.

Run the offline tests:

```bash
python -m unittest research.tests.test_sec_fact_selection -v
```
## Automated SEC historical pilot coverage audit

`research/sec_pilot_coverage.py` resolves the fixed pilot's current tickers to current SEC CIKs, retrieves Company Facts, and produces candidate input coverage by annual July 1 snapshot. It uses the current SEC ticker file for present-day issuer resolution only—not as historical ticker evidence.

```bash
export SEC_USER_AGENT="Research Project contact@example.com"
python research/sec_pilot_coverage.py
```

Outputs are written to `research/sec_pilot_audit/`. Review the issuer-name mapping and candidate tags before using any facts. The script does not compute scores or performance. See [HISTORICAL_FORMULA_INPUT_AUDIT.md](HISTORICAL_FORMULA_INPUT_AUDIT.md).
