# First live adjusted-price observations

Retrieved 2026-12-06 by the research-branch GitHub Actions smoke test using yfinance 1.8.0 and Yahoo Finance.

## Scope

- Requested dates: 2025-07-01 through 2026-07-01.
- Symbols: WMT, TGT, HD, LOW, COST, AZO, and SPY.
- All seven symbols returned 259 daily rows.
- All seven had exact observations on both requested dates.
- No retrieval or validation failures were reported.
- Returns use the ratio of Yahoo `Adj Close` values. Yahoo describes this field as adjusted for dividends and splits; dividends are not added a second time.
- The run observed four dividend events for each of WMT, TGT, HD, LOW, COST, and SPY; none for AZO. No split events were observed in the retrieved windows.

## Observed adjusted returns

| Symbol | Start Adj Close | End Adj Close | Adjusted return |
|---|---:|---:|---:|
| WMT | 97.192764 | 108.560104 | +11.6957% |
| TGT | 98.047226 | 128.393494 | +30.9507% |
| HD | 358.476990 | 345.996185 | -3.4816% |
| LOW | 221.449112 | 219.168243 | -1.0300% |
| COST | 950.731750 | 896.650757 | -5.6884% |
| AZO | 3718.590088 | 3218.149902 | -13.4578% |
| SPY | 609.368103 | 743.912720 | +22.0794% |

Exact observations, event counts, and conventions are in `YAHOO_PRICE_PILOT_2025_2026.csv`.

## Interpretation and limitations

This is a successful **data retrieval and calculation smoke test**, not an independently audited market-data record and not a backtest of the app's stock-selection strategy. Yahoo Finance is an unofficial data source and may revise historical observations. The results have not yet been cross-checked against a second market-data provider.

The six-stock set is a small, current-company sample and is not survivorship-controlled. These realized returns must not be used as if they were known at the July 1, 2025 snapshot. No risk, valuation, quality, or overall historical score has been calculated from this price file.

The adjusted-price convention is intended to capture dividends and splits through Yahoo's adjusted close. Dividend event amounts are retained only as diagnostics and are not added to the adjusted-price return.

No raw daily price history is stored in this committed output; it records only the two endpoint observations and validation summaries.
