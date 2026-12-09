# Four-snapshot strategy comparison — July 2022 to July 2025

## Scope

This report combines the four existing six-company research snapshots: July 1, 2022; July 1, 2023; July 1, 2024; and July 1, 2025. Each snapshot ranks WMT, TGT, HD, LOW, COST and AZO within that six-stock set, selects the top three for Risk, Valuation, Quality and Overall, and equal-weights those selections for the following approximately one-year holding period. SPY is the benchmark.

The 2025 snapshot was already assembled in the single-period pilot and has been reused here rather than reconstructed a second time. Its full-factor tests passed in the research validation workflow.

## Period-by-period results

| Snapshot | Strategy | Top three | Portfolio return | SPY | Difference |
|---|---|---|---:|---:|---:|
| 2022 | Risk | TGT, WMT, HD | +14.12% | +18.31% | -4.19 pp |
| 2022 | Valuation | AZO, COST, LOW | +18.84% | +18.31% | +0.54 pp |
| 2022 | Quality | COST, WMT, HD | +19.14% | +18.31% | +0.83 pp |
| 2022 | Overall | AZO, COST, HD | +13.77% | +18.31% | -4.54 pp |
| 2023 | Risk | TGT, AZO, HD | +12.35% | +24.60% | -12.25 pp |
| 2023 | Valuation | COST, AZO, LOW | +24.02% | +24.60% | -0.58 pp |
| 2023 | Quality | TGT, COST, WMT | +34.14% | +24.60% | +9.54 pp |
| 2023 | Overall | TGT, COST, WMT | +34.14% | +24.60% | +9.54 pp |
| 2024 | Risk | AZO, TGT, WMT | +17.38% | +14.67% | +2.71 pp |
| 2024 | Valuation | COST, AZO, HD | +20.71% | +14.67% | +6.04 pp |
| 2024 | Quality | TGT, COST, WMT | +12.69% | +14.67% | -1.99 pp |
| 2024 | Overall | COST, TGT, WMT | +12.69% | +14.67% | -1.99 pp |
| 2025 | Risk | LOW, COST, WMT | +1.66% | +22.08% | -20.42 pp |
| 2025 | Valuation | TGT, WMT, HD | +13.05% | +22.08% | -9.02 pp |
| 2025 | Quality | AZO, HD, LOW | -5.99% | +22.08% | -28.07 pp |
| 2025 | Overall | LOW, HD, AZO | -5.99% | +22.08% | -28.07 pp |

Exact unrounded values and observed price dates are in `MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv`.

## Summary across the four periods

The table below reports the arithmetic average and median of the four separate one-year returns. These are descriptive summaries of four overlapping-in-time historical windows, not a compounded portfolio track record.

| Strategy | Average annual return | Median annual return | Periods beating SPY |
|---|---:|---:|---:|
| Risk | +10.20% | +13.24% | 1 of 4 |
| Valuation | +19.16% | +19.43% | 2 of 4 |
| Quality | +14.99% | +15.39% | 2 of 4 |
| Overall | +13.65% | +13.23% | 1 of 4 |
| SPY | +19.91% | +20.19% | — |

For Overall, the average excess return versus SPY was **-6.26 percentage points** across the four periods. Overall beat SPY in **one of four** periods (2023), with its best result in 2023 (+34.14%) and worst in 2025 (-5.99%).

## Interpretation and important limitations

- This is a four-period exploratory demonstration, not evidence that the factors predict future returns. Four annual observations and six stocks per snapshot are far too small for statistical conclusions.
- The six companies come from the current app universe. The sample therefore retains survivorship/current-universe bias and excludes companies that disappeared, failed, merged or left the universe.
- Percentile ranks are calculated only among these six companies, not across the full retail category peer universe used by the app.
- The snapshots were assembled over several research iterations. Debt and lease mappings are not fully harmonized across all four years; the 2022 pilot has known differences from the debt-only mapping used in later snapshots. The 2025 EBIT inputs also use issuer-specific filing mappings (including reconstructed EBIT for some issuers), rather than one provider-parity field across all six companies.
- EBIT is a filing-derived proxy, not certified parity with Yahoo Finance's historical EBIT field. Other filing-based factors are reconstructions, not archived point-in-time Yahoo downloads.
- Yahoo Finance adjusted-close data is unofficial and may be revised. Adjusted Close is used for total returns because it incorporates dividends and splits; dividends are not added again.
- The first trading session on or after the snapshot date is used for prices. July 1, 2023 was a Saturday, so the 2023 start price is July 3, 2023. The one-year anniversary endpoint likewise uses the first trading session on or after the anniversary.
- The portfolios select three stocks and equal-weight them. There are no transaction costs, slippage, taxes, rebalancing or cash drag.
- Results do not change the Store or Fitting Room and should not be treated as investment advice or a recommendation.

## Research status

All four snapshot result sets now exist on `research/sec-pit-diagnostics`. The 2025 snapshot reuses the earlier tested pilot outputs. The combined comparison is a reporting layer only; it does not resolve the remaining cross-snapshot data-mapping limitations. The Back Office should remain unchanged until the inputs and mappings are reconciled and the combined results are independently reviewed.
