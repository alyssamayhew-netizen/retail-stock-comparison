# Backtest data design — research specification

This is the working design for a future historical test. It is deliberately separate from the live Streamlit app.

## 1. Data sources and what each can prove

| Need | Candidate source | What it provides | Remaining limitation |
|---|---|---|---|
| Historical financial statements | SEC EDGAR Company Facts + filing archives | Standard-taxonomy XBRL facts and filing history | Custom company tags and dimensional facts may be absent; formula equivalence still needs checking |
| Historical list of filers | SEC quarterly/daily filing indexes | Company name, form, CIK, filing date, filing path from 1994Q3 onward | Index alone does not identify historical retail SIC/category or exchange listing status |
| Historical daily prices including inactive names | Wiki Prices / Quandl WIKI archive | A candidate free archive documented as 3,199 US stocks, 1962–2018, including delisted companies | Old dataset; local archive required; coverage, delisting returns, corporate actions, and ticker identity must be audited before use |
| Recent prices | Yahoo Finance via yfinance | Convenient current and historical prices for many active tickers | Not a proven complete delisted-security database; cannot alone establish survivorship-free coverage |

## 2. Point-in-time rules

1. A financial fact is unavailable until its filing is public. The fiscal period end is not the availability date.
2. Use the filing date as the initial availability gate. For a conservative daily backtest, only trade from the next market session after that filing date. A later implementation may use the SEC acceptance timestamp, but should not assume same-day tradability.
3. At each rebalance date, select the latest eligible filing that was public by that date. Never use a later amendment/restatement or a later fiscal period.
4. Keep the source accession number, form, filed date, period start/end, unit, and taxonomy tag attached to every fact.
5. Do not mix quarterly and annual durations. Instantaneous balance-sheet facts and duration income/cash-flow facts need different period handling.
6. Do not silently combine candidate tags. Record the selected tag and document the definition used for every formula input.

## 3. Formula compatibility gates

Before calculating historical scores, compare each input against the exact Google Colab notebook definition:

- NWC and NWC/TA: current assets less current liabilities; denominator total assets.
- STA: (net income less operating cash flow) divided by total assets.
- SNOA: (total debt + total equity - cash) divided by total assets. Debt and cash components require a consistent, non-duplicated definition.
- CFOA: four annual free-cash-flow values summed and divided by total assets from the oldest of those four periods. SEC capex tags must be validated against the notebook's Yahoo Finance FCF row.
- Altman Z: preserve the notebook's exact four terms and coefficients. Do not substitute a different Altman variant.
- BM: common stock equity divided by market capitalization.
- Earnings Yield: EBIT divided by enterprise value.
- ROC: EBIT divided by invested capital.
- MS and MG: preserve the notebook's four-margin stability and three-period geometric growth calculations.
- Market cap and enterprise value need a market price and point-in-time share/debt/cash inputs. A current share count or current debt figure cannot be backfilled into old dates.
- OperatingIncomeLoss is only a candidate EBIT proxy. It must not be assumed identical to Yahoo Finance EBIT without reconciliation.
- SEC XBRL may omit company-specific extensions; missing a standard tag is not proof the company did not report the item.

## 4. Universe and survivorship

A defensible universe must include securities that were eligible at each historical date, not just firms still listed today. SEC indexes are a promising way to discover historical filers, but they are not a ready-made retail-company universe. Historical industry classification, ticker/symbol changes, exchange listing intervals, mergers, bankruptcies, and terminal delisting proceeds all need explicit treatment.

A current-company-only test may be useful as a code demonstration, but it must be labelled **survivor-only / survivorship-biased** and must not be presented as a valid historical performance estimate.

## 5. Candidate historical-price archive

The ml4t/data provider documentation describes a local Wiki Prices archive with 3,199 US stocks, 15.4 million rows, 1962–2018 coverage, and delisted names. It also states that the data stopped updating on 2018-03-27 and requires a local Parquet archive. Provider reference: https://github.com/ml4t/data/blob/main/docs/providers/wiki_prices.md. Treat this as a research lead, not as validated coverage. Before adopting it, verify the archive's provenance, exact symbol list, split/dividend treatment, delisting outcomes, and whether all selected securities can be mapped to stable issuer identities.


### Archive audit plan and identity bridge

A separate local-file audit utility now checks the archive's actual Parquet columns and basic integrity before we use it. It looks for a symbol field, date field, close/adjusted-close field, dividend field, and split field; it also reports duplicate symbol/date observations and missing prices. This is only a structural audit. Even if dividend and split columns exist, their definitions, completeness, and treatment of delistings still need source-level verification.

The provider documentation establishes the archive's headline coverage and delisted-name claim, but does not by itself prove that each security has a usable terminal return or a reliable historical issuer identifier. The historical price symbols must therefore be bridged to SEC CIKs using dated issuer/security identity evidence. The SEC itself says its ticker/CIK association files are periodically updated and do not guarantee accuracy or scope; they are current lookup aids, not a historical ticker ledger. A current ticker-to-CIK lookup is not sufficient for old symbols, ticker reuse, mergers, or changed listings. We can use SEC CIKs as stable issuer keys once the historical symbol-to-CIK link is independently established.

One caution from the source review: a community status report describes a 14-column version with dividend, split, and adjusted-price fields, while the primary provider page only summarizes OHLCV coverage and says the archive is local. We must inspect the exact downloaded file rather than assume that every mirror has the same schema.


### Acquisition reality check

The local-file provider documentation does **not** mean the archive can be downloaded anonymously. A maintained downloader example for the same WIKI/PRICES archive explicitly requires a NASDAQ Data Link API key. A community status report also lists a Kaggle mirror, but that route requires a Kaggle account and is not an independently verified primary-source distribution. We should not assume either route is available without credentials or that a free account still grants the full historical table.

For now, the price archive is a promising source but **not yet in hand**. Do not hard-code an assumed download endpoint or tell the user the 631 MB file is freely downloadable without qualification. The archive is frozen at 2018-03-27; it can support a historical pre-2018 experiment only if obtained and audited. It cannot, by itself, extend a backtest to the present.

The SEC master filing index provides a complementary path: filing indexes from 1994Q3 onward contain company name, form, CIK, filing date, and filing path. A local parser now extracts annual filing records. Those records can help build a dated issuer filing inventory, but the index does not contain tickers or SIC codes. Retail classification and historical symbol-to-CIK identity remain separate validation tasks.

A practical first backtest window, if the archive is obtained, may be 2009-2018: that overlaps the SEC's XBRL reporting era and the historical price archive. This is a proposed test window, not a claim that all required financial facts or historical retail names are already available.


### Historical SIC classification dataset

The University of Notre Dame Software Repository for Accounting and Finance publishes 10-X Header Data for 1993-2025. Its documentation says the CSV contains more than 1.4 million filing-header records, including filing date, form type, issuer CIK, company name, and the company's reported SIC classification, plus former company names. It also cautions that multi-filer submissions can produce duplicate observations and that missing values are blank. Source: https://sraf.nd.edu/sec-edgar-data/10-x-header-data/.

A new research utility ingests that CSV in chunks and retains annual 10-K variants with retail SIC codes. The initial SIC ranges are 5200-5799 and 5900-5999, excluding 5800-5899 eating/drinking places. This is a broad candidate screen, not a final business taxonomy. A company can change SIC over time, and conglomerates or service-heavy firms require review.

This dataset materially improves the historical issuer-universe plan because it supplies filing-date SIC and CIK records; it does **not** supply historical stock tickers or exchange listing intervals. We still need a reliable dated bridge from each Wiki Prices symbol to issuer CIK. The SEC master index parser remains a useful independent filing-inventory tool, but the Notre Dame file is the more direct first choice for historical SIC.


### Free price-data alternatives checked (2026-12-06)

A further source check did not establish a dependable, free, broad-universe daily-price archive that meets the Version 1 requirements:

- **Wiki Prices / WIKI/PRICES:** Community-maintained documentation still describes roughly 3,199 US symbols, 1962-2018 coverage, and delisted names. However, the archive is frozen at 2018-03-27, and current free-download entitlement through Nasdaq Data Link is not verified. Some third-party downloader documentation says an API key is required, but that alone does not prove the dataset is currently available to a free account. Do not make this the assumed acquisition path.
- **Sharadar:** Its current public site advertises a free entry-level sample for the 30 Dow Jones Industrial Average companies, including fundamentals and market data. That is useful for a small pipeline smoke test, but it is not a broad retail universe and cannot support a retail-sector survivorship-free backtest. Nasdaq's current SEP documentation labels the 21,000-company historical equity-prices dataset Premium.
- **Yahoo Finance / yfinance:** Remains a possible no-cost source for active/current symbols and recent price-history prototyping, but it is unofficial and does not establish complete delisted-security coverage. It cannot solve survivorship bias on its own.

**Decision:** Keep the backtest engine data-agnostic. If useful, use a clearly labelled small sample to test ingestion and return calculations, but do not publish portfolio-performance results or claim a representative historical retail universe until price history, corporate actions, delisting outcomes, and issuer identity links are independently validated. No paid source is being adopted.


### MarketParquet source review and audit utility (2026-12-06)

The provider's current public documentation distinguishes two access routes: the latest seven daily files are advertised as downloadable without an account, while the rolling one-year daily sample is listed as a free tier delivered through a free account. The free sample covers stocks, ETFs, and futures, with the complete historical archive sold separately. Sources: https://marketparquet.com/ and https://marketparquet.com/pricing.

Daily files contain `date`, `symbol`, `asset_type`, OHLC, and volume. Files dated before 2026-03-27 use a legacy `timestamp` column instead of `date`. The source says OHLC is split-adjusted and dividends are not embedded, so a close-to-close backtest using this feed alone would be a price-return test, not a total-return test. Sources: https://marketparquet.com/documentation and https://marketparquet.com/data-quality.

The provider says recently delisted tickers are merged in weekly and marked with a `-DELISTED` suffix. It also describes a large cumulative history of inactive symbols. These are provider claims and the published pages contain differing headline counts of cumulative symbols; we should rely on observed file-level counts and independently test issuer identity and delisting coverage, not quote one aggregate count as verified. Source: https://marketparquet.com/data-quality.

A closer review of the provider's data license indicates that research and internal use are permitted, raw-file redistribution is not, and derived aggregate results may be published subject to the license. We must not ship raw files or expose extractable OHLCV histories in the Streamlit app. Source: https://marketparquet.com/pricing and https://marketparquet.com/fr/license (English version controls where translations differ).

A new local-file audit utility, `research/marketparquet_audit.py`, checks the observed date/timestamp schema, symbol count, delisted-suffix rows, duplicate symbol/date rows, missing closes, and whether dividend/split fields actually exist. Tests cover both the newer `date` and legacy `timestamp` schema. It does not validate the correctness of adjustments or terminal delisting proceeds.

**Decision unchanged:** this is a useful no-cost recent-year smoke-test source, not a substitute for multi-year historical data. We have not downloaded and audited the one-year sample in this environment. The app remains disconnected from it, and no backtest performance claims are justified.



A closer review of the provider's current documentation confirms the free tier is approximately the most recent 365 days of daily US stock/ETF/futures files, with unlimited downloads after creating a free account. The provider says the daily files are split-adjusted, and its data-quality page describes delisted listings as retained with a `-DELISTED` suffix. The free sample does **not** include dividends in the price series, so it is unsuitable for dividend-inclusive portfolio returns without a separately validated dividend source. Sources: https://marketparquet.com/pricing, https://marketparquet.com/documentation, https://marketparquet.com/data-quality.

The provider states that prices are licensed from an institutional market-data vendor and that delisted histories are merged weekly. These are provider claims, not independent verification. A new local-file audit utility, `research/marketparquet_audit.py`, checks the observed date/timestamp schema, symbol count, delisted-suffix rows, duplicate symbol/date rows, missing closes, and whether dividend/split fields actually exist. Tests cover both the newer `date` and legacy `timestamp` schema. It does not validate the correctness of adjustments or terminal delisting proceeds.

The provider's data license permits personal research/backtesting and publication of derived aggregate results, but prohibits redistribution of raw files or embedding extractable OHLCV histories in a public product. This means the free sample may be suitable for private pipeline validation and derived research, but we must not ship the raw files or expose the underlying price series in the Streamlit app. Source: https://marketparquet.com/pricing and https://marketparquet.com/fr/license (English version controls where translations differ).

**Decision unchanged:** this is a useful no-cost recent-year smoke-test source, not a substitute for multi-year historical data. We have not downloaded or audited an actual provider file yet. The app remains disconnected from it, and no backtest performance claims are justified.

### Additional free price-data leads checked (2026-12-06)

Two further leads are worth recording, but neither removes the main historical-data blocker:

- **MarketParquet free tier:** Its own documentation advertises a free account with roughly one year of daily data for every US stock, including tickers that delisted during that year. The daily bars are split-adjusted, but dividends are not embedded. Its documentation explicitly says the free files are a sample without a redistribution license; the full archive is paid. This could be a convenient end-to-end ingestion/schema smoke test if we decide to create an account, but one year is too short for the planned multi-year annual-rebalance backtest and close-only price returns would omit dividends. Source: https://marketparquet.com/guides/free-historical-stock-data.
- **Community S&P 500 history project:** A public GitHub project publishes a point-in-time S&P 500 membership and price dataset, with a claimed long history and detailed verification notes. It is not a retail-wide universe: it covers only S&P 500 constituents. Its README says portions of the historical data derive from CRSP and other sources, while its build pipeline also uses Yahoo and optional Tiingo recovery. Although the release is publicly downloadable, the source/licensing chain and redistribution permissions need review before we rely on it. It may be useful as a research lead for a benchmark cross-check, not as an assumed clean, unrestricted source. Source: https://github.com/Johnbrick123/sp500-data.
- **Stooq:** Recent third-party monitoring reports that automated CSV access is gated and unreliable, and the available terms/licensing are not sufficiently clear for us to treat it as a dependable backtest source. It does not close the delisted-security and corporate-action validation gaps. Source: https://financialliterature.com/data/stooq/.

**Updated conclusion:** There is now a plausible no-cost route to test a full-universe *recent-year* price ingestion pipeline, but we still have no verified no-cost source for the multi-year, dividend-aware, delisted-inclusive retail price history required by Version 1. Do not shrink the planned test window silently or substitute a survivor-only/current-company test and label it representative. A recent-year smoke test can be pursued separately from the eventual historical performance study.

## 6. Go / no-go decision

Do not build or publish performance results until all of these pass:

- The SEC diagnostic runs successfully and its outputs are reviewed.
- Each formula input has a validated tag mapping or is explicitly unavailable.
- Historical prices are available for the chosen securities, including terminal outcomes where relevant.
- The historical universe is dated and includes failed/delisted names, or the results are clearly labelled as biased and illustrative.
- Corporate actions, missing prices, delisting proceeds, rebalancing timing, and benchmark treatment are documented.
- Unit tests pass and a small hand-checked sample reproduces the expected calculations.

## 7. Current status

**Not yet a valid backtest.** The SEC tag diagnostic is a first data-coverage check. Live SEC requests have not yet been successfully executed in this environment, and the Wiki Prices archive has not been obtained or audited. No backtest returns should be calculated or shown until those validations are complete.
