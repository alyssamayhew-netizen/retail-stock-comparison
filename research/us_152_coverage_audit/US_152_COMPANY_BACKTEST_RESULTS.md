# 152-company company-level historical return backtest

**Universe:** 152 additional US-listed companies from the current app universe; the six-company factor-strategy pilot is reported separately.
**Periods:** four approximately one-year holding periods beginning July 1, 2022, 2023, 2024 and 2025.
**Price convention:** Yahoo Finance adjusted close, which incorporates split and dividend adjustments; dividends are not added separately.
**Benchmark:** SPY using adjusted close over the same annual windows.

## Coverage

- **595 of 608** company-period return observations are available.
- **147 of 152** companies have all four annual return observations.
- The remaining companies have partial or no observations because of listing/price-history limits; missing periods are left blank, not filled with zero.
- Entry and exit use the first available trading session on or after the snapshot and its one-year anniversary, within seven calendar days.

## Equal-weight current-universe results

| Snapshot | Companies with returns | Equal-weight return | SPY return | Difference | Companies beating SPY |
|---|---:|---:|---:|---:|---:|
| 2022-07-01 | 147/152 | +4.47% | +18.31% | -13.83 pp | 45 |
| 2023-07-01 | 148/152 | +6.71% | +24.60% | -17.90 pp | 34 |
| 2024-07-01 | 150/152 | +4.01% | +14.67% | -10.66 pp | 54 |
| 2025-07-01 | 150/152 | +22.67% | +22.08% | +0.59 pp | 58 |

The equal-weight result is the arithmetic average of the available company returns for each year. It is a broad-universe reference portfolio, not a factor-ranked stock-selection strategy. The number of included companies is shown because it varies by period.

## Important limitations

- The 152-company universe is drawn from companies in today's app, so current-universe selection and survivorship bias remain.
- The broad panel measures realized company returns; it does not claim to reconstruct historical factor scores or rankings for all 152 companies.
- The four-period factor-strategy comparison for Risk, Valuation, Quality and Overall remains the separate six-company pilot.
- Yahoo adjusted prices are unofficial and may be revised; delisting proceeds may be incomplete.
- No transaction costs, taxes, slippage or cash drag are modelled.
- These results are exploratory and do not establish predictive power or investment merit.

## Data files

- US_152_COMPANY_BACKTEST_RETURNS.csv — one row per company and snapshot.
- US_152_COMPANY_BACKTEST_SUMMARY.csv — four-period summary for each company.
- US_152_UNIVERSE_BACKTEST_SUMMARY.csv — equal-weight universe and SPY comparison by year.
