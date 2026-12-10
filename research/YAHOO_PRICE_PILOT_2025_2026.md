# First live adjusted-price observations

Retrieved 2026-12-06 by the research-branch GitHub Actions smoke test using yfinance 1.8.0 and Yahoo Finance.

## Scope

- Requested dates: 2025-07-01 through 2026-07-01.
- Symbols: WMT, TGT, COST, HD, LOW, AZO, and SPY.
- All seven symbols returned 259 daily rows.
- All seven had exact observations on both requested dates.
- No retrieval or validation failures were reported.
- The raw `Close` column is retained for historical market-cap reconstruction. Yahoo's `Close` is split-adjusted but not dividend-adjusted; it must be paired with a share count on the same split-adjusted share basis.
- Returns use the ratio of Yahoo `Adj Close` values, which is dividend- and split-adjusted. Dividend event amounts are diagnostics only and are not added a second time.
- Four dividend events were observed for WMT, TGT, HD, LOW, COST, and SPY; none for AZO. No split events were observed in the retrieved windows.

## Observed endpoint prices and returns

| Symbol | Start Close | Start Adj Close | End Close | End Adj Close | Adjusted return |
|---|---:|---:|---:|---:|---:|
| WMT | 98.2400 | 97.1928 | 108.8200 | 108.5601 | +11.6957% |
| TGT | 103.8500 | 98.0472 | 130.2900 | 128.3935 | +30.9507% |
| HD | 373.1600 | 358.4770 | 350.8400 | 345.9962 | -3.4816% |
| LOW | 228.6400 | 221.4491 | 221.9200 | 219.1682 | -1.0300% |
| COST | 985.9600 | 950.7319 | 924.6700 | 896.6508 | -5.6884% |
| AZO | 3718.5901 | 3718.5901 | 3218.1499 | 3218.1499 | -13.4578% |
| SPY | 617.6500 | 609.3682 | 745.7600 | 743.9127 | +22.0794% |

Exact observations, event counts, and conventions are in `YAHOO_PRICE_PILOT_2025_2026.csv`.

## Interpretation and limitations

This is a successful **data retrieval and calculation smoke test**, not an independently audited market-data record and not a backtest of the app's stock-selection strategy. Yahoo Finance is an unofficial data source and may revise historical observations. The results have not yet been cross-checked against a second market-data provider.

The six-stock set is a small, current-company sample and is not survivorship-controlled. These realized returns must not be used as if they were known at the July 1, 2025 snapshot. No risk, valuation, quality, or overall historical score has been calculated from this price file.

Use `Close`, not `Adj Close`, for the historical market-cap price input. Use `Adj Close` only for dividend- and split-adjusted holding-period returns. Historical shares outstanding still need to be sourced and reconciled to the same share basis.

No raw daily price history is stored in this committed output; it records only the two endpoint observations and validation summaries.
