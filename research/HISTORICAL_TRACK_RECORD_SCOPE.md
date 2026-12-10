# Historical Track Record: revised scope

## Decision

The first useful deliverable is a small historical track-record experiment using **only the US companies already present in the live app's current company universe**. Do not build a new historical all-market universe, add delisted companies, or change the live Store or Fitting Room.

The current `retail_company_scores.csv` snapshot contains 180 rows: 158 United States companies, 21 Canadian companies, and 1 Bermuda company. The initial experiment is US-only, so its fixed starting universe is the 158 US tickers in that file. Re-check the file before running the experiment and record its checksum/version so the tested universe is reproducible.

This is intentionally a **retrospective historical estimate**, not a survivorship-bias-free institutional backtest. Because the universe is selected from companies in today's app, companies that disappeared before today are absent. State this limitation prominently in any results and in the student-facing explanation.

## Proposed experiment

- Prediction snapshots: July 1 each year, subject to verified data availability.
- Holding period: from the first tradable session after the snapshot to the last tradable session on or before the next July 1 snapshot (approximately 12 months).
- Strategies: Overall, Risk, Valuation, and Quality, using the existing app's formula definitions, directions, category-relative scoring rules, and weights where they can be reconstructed faithfully.
- Portfolio construction: equal-weight the top-ranked eligible companies for each strategy. Select a conservative top-N only after the pilot establishes how many companies have complete data; do not silently shrink a portfolio when a selected holding is missing.
- Benchmark: one broad US market benchmark, with the same return convention as the stocks.
- Display: historical prediction/rank/recommendation beside subsequent realized return; summarize strategy and benchmark results only when all required observations are present.

July 1 is a target snapshot date, not an assumption that all companies have filed by then. For every company and year, use only financial statements whose filing/availability date is on or before the snapshot. If a filing was accepted after market close, treat it as usable from the next trading session. The first trading close after the snapshot is the entry price. Apply the same timing convention to the benchmark.

## Historical score reconstruction

Reconstruct scores from historical annual financial statements and historical market data. The current CSV's present-day formula scores must **not** be copied backward into historical years.

Before producing a score, document the historical input mapping for each formula. Do not silently substitute unlike definitions (for example, Yahoo EBIT or Invested Capital for an SEC concept without reconciliation). If an input cannot be reconstructed with an acceptable definition, mark that formula/company/year unavailable and let the existing eligibility rules determine whether a strategy score can be calculated.

Category-relative percentiles should be calculated within the historical experiment's fixed company list and the app's corresponding retail categories, not using today's scores. Preserve the app's minimum-category-size fallback behavior if that can be reproduced from the current scoring implementation.

## Data and validation gates

1. Freeze and document the 158-US-company ticker list from the current CSV.
2. Build a small, diverse pilot (roughly 10-20 current-universe tickers across retail categories).
3. Audit historical annual statement coverage, filing dates, required formula inputs, price history, dividends/splits, and benchmark coverage for the proposed July snapshots and subsequent 12-month periods.
4. Verify formula mappings against the current app/notebook. Record unavailable fields and exclusions with reasons.
5. Test calculations on hand-checkable examples and ensure the benchmark and stock returns use the same dividend/split convention.
6. Expand to all 158 current-universe companies only if the pilot passes the data and calculation checks.

No historical performance figures should be published until these gates pass. If only split-adjusted prices are available, label returns as price returns and do not describe them as total returns. If a selected holding has missing return data, do not silently remove it from the portfolio; report the period as incomplete or apply a predeclared, defensible delisting/terminal-value rule supported by data.

## Scope exclusions

- No Alpha Vantage historical listing-universe integration is required for this fixed-current-universe experiment.
- No attempt to reconstruct all historical US listings or a comprehensive ticker-to-CIK master.
- No additional companies beyond the current app universe.
- No Canadian or Bermuda companies in the initial experiment.
- No monthly/intraday rebalancing, taxes, transaction costs, or slippage in the first version.
- No changes to `app.py`, `pages/0_The_Store.py`, or `pages/1_The_Fitting_Room.py`.
- No paid data subscriptions, accounts, or purchases.

## Honest description for a project report

"This project conducts a retrospective historical estimate of how the app's existing retail-stock scoring strategies would have ranked a fixed set of currently covered US companies at annual July 1 snapshots. Those reconstructed rankings are compared with subsequent approximately 12-month stock returns and a broad-market benchmark. Because the test universe is drawn from companies covered by the current app, the experiment is subject to survivorship and current-universe selection bias and should not be interpreted as a fully survivorship-controlled historical backtest."

The research branch's existing annual backtest engine is only a scaffold. Its January rebalance dates and input assumptions must be adapted and tested for the July snapshot design before it is used.
