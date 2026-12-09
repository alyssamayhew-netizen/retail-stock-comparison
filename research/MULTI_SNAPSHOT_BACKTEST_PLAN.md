# Multi-snapshot backtest — research plan

## Purpose

Extend the July 1, 2025 single-snapshot pilot into a small repeated historical test. The goal is to evaluate whether the same four strategy variants (Risk, Valuation, Quality and Overall) produced useful selections across different market environments.

This is a research extension only. It does not change the Store or Fitting Room, and it does not change the main branch.

## Proposed pilot design

- Keep the same six companies: WMT, TGT, HD, LOW, COST and AZO.
- Use four calendar snapshot dates: July 1, 2022; July 1, 2023; July 1, 2024; and July 1, 2025.
- For market prices, use the first trading session on or after each snapshot date. For the one-year endpoint, use the first trading session on or after the following July 1.
- At each snapshot, use only annual financial information from filings accepted by the SEC on or before the snapshot date. If a filing was accepted after the market close on a trading day, treat it as available from the next trading session.
- Calculate each snapshot independently. Do not reuse July 2025 financial values for earlier snapshots.
- Apply the existing factor directions and category weights. Use filing-reported operating income consistently as the EBIT candidate for Earnings Yield, ROC and Altman Z, and label this as a proxy rather than claiming exact historical Yahoo EBIT parity.
- Rank the six companies within each snapshot, select the top three for each strategy, and equally weight the selected stocks.
- Measure stock and SPY performance with the same split- and dividend-adjusted price convention. Do not add dividends a second time.
- Exclude transaction costs, slippage and taxes in this exploratory version.

## Required outputs

1. A point-in-time input coverage register showing the filing and data availability for every ticker and snapshot.
2. A snapshot-level results file containing each company's factors, percentiles, strategy scores, ranks and subsequent one-year return.
3. A strategy-period summary showing top-three picks, portfolio return and SPY comparison for every snapshot.
4. A combined summary showing the distribution of results across periods (for example, average and median annual return, number of periods outperforming SPY, and worst/best period).
5. A Back Office view that lets the user choose a snapshot and company, while also showing cross-period strategy performance.

## Data and interpretation safeguards

- The current research inputs contain a fully assembled July 1, 2025 snapshot and its July 1, 2026 price endpoint only. Earlier snapshots require new point-in-time filing reconstructions and historical price observations.
- Never duplicate or shift the 2025 factor values to manufacture earlier observations.
- Keep a clear missing-data record. Do not silently substitute later filings, future financial information, or zero for unavailable values.
- The six names are drawn from the current app universe, so the multi-period exercise retains survivorship/current-universe bias.
- Percentiles will be relative to these six names, not the full category-based retail peer universe used by the app.
- Four periods and six companies remain a small exploratory sample, not statistical validation or evidence of predictive power.
- Preserve the existing one-period pilot as a baseline and do not change the Store or Fitting Room until the multi-period calculations and tests are validated.

## Current status

- Created `research/HISTORICAL_10K_AVAILABILITY_REGISTER.csv` with 24 company/snapshot rows covering all six tickers at all four proposed snapshot dates.
- Identified the latest annual 10-K fiscal period and filing date available before each snapshot. The selected filing dates are all well before July 1, so none of these annual filings is a same-day-after-close edge case.
- Added SEC filing document URLs and accession identifiers to the register. The 2022–2024 SEC filing document URLs were opened and checked for availability; the 2025 rows reuse the filing references from the existing pilot.
- The register establishes filing availability only. It does not yet contain reconstructed historical factor inputs, point-in-time shares/market capitalizations, or historical price endpoints.

- Began the July 1, 2022 snapshot with Walmart (WMT) as the first company-level reconstruction.
- Added a source-backed point-in-time snapshot input row and four-year annual history for WMT. The FY2022 10-K and FY2021 10-K provide the annual balance-sheet, income-statement, cash-flow and gross-margin history; a June 3, 2022 10-Q provides the latest located pre-snapshot share count of 2,741,150,050 as of June 1, 2022.
- Reconstructed the four annual FCF values (FY2022–FY2019), totaling $68,844 million, and the four Yahoo-equivalent gross margins needed for MS/MG. The preliminary CFOA is 28.1157%, MS is 122.1494 and MG is approximately +0.0013% per year.
- Recorded preliminary point-in-time calculations for NWC/TA, BM, EY, ROC, Altman Z and SNOA, but marked valuation/capital-structure-dependent values provisional. STA remains uncalculated pending confirmation of its exact current-app definition and required lagged inputs.
- Recorded the separately presented finance-lease obligations rather than silently folding them into debt. Exact mapping to Yahoo's debt fields still needs validation.
- Identified the 2022 WMT share count and a split-adjusted July 1, 2022 close. The market-cap calculation uses the official 3-for-1 split factor to put historical shares and price on matching units. This is a provisional close for market-cap purposes, not an adjusted-close return series.
- No strategy score, stock selection, or holding-period return has been calculated from the WMT-only record. The adjusted WMT/SPY endpoint series and remaining five companies still need to be reconstructed.
- Added automated validation tests for the WMT July 2022 snapshot inputs, filing cutoffs, four-year FCF and margin calculations, and split-adjusted market-cap units. GitHub Actions passed the full offline suite: 119 tests passed, including all six new WMT-specific checks.

Next steps: finish validating WMT's STA, debt/lease mapping and adjusted price endpoints; then use the same audited schema for the other five companies at the July 2022 snapshot. Only after all six companies at a snapshot have comparable inputs should we calculate percentiles and strategy selections. No multi-period performance result should be displayed until the point-in-time inputs, price endpoints, calculations and automated tests pass.
