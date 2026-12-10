# Four-snapshot strategy comparison — harmonized inputs

This is the updated four-period summary after applying the common debt-only and operating-income conventions documented in [HISTORICAL_INPUT_HARMONIZATION.md](HISTORICAL_INPUT_HARMONIZATION.md). The original, pre-harmonization comparison is preserved in `PRE_HARMONIZATION_MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv`.

## Period-by-period results

| Snapshot | Strategy | Top three | Portfolio return | SPY | Difference |
|---|---|---|---:|---:|---:|
| 2022 | Risk | TGT, WMT, HD | +14.12% | 18.31% | -4.19 pp |
| 2022 | Valuation | AZO, COST, LOW | +18.84% | 18.31% | +0.54 pp |
| 2022 | Quality | COST, WMT, HD | +19.14% | 18.31% | +0.83 pp |
| 2022 | Overall | AZO, COST, HD | +13.77% | 18.31% | -4.54 pp |
| 2023 | Risk | TGT, AZO, HD | +12.35% | 24.60% | -12.25 pp |
| 2023 | Valuation | COST, AZO, LOW | +24.02% | 24.60% | -0.58 pp |
| 2023 | Quality | TGT, COST, WMT | +34.14% | 24.60% | +9.54 pp |
| 2023 | Overall | TGT, COST, WMT | +34.14% | 24.60% | +9.54 pp |
| 2024 | Risk | AZO, TGT, WMT | +17.38% | 14.67% | +2.71 pp |
| 2024 | Valuation | COST, AZO, HD | +20.71% | 14.67% | +6.04 pp |
| 2024 | Quality | TGT, COST, WMT | +12.69% | 14.67% | -1.99 pp |
| 2024 | Overall | COST, TGT, WMT | +12.69% | 14.67% | -1.99 pp |
| 2025 | Risk | AZO, TGT, HD | +4.67% | 22.08% | -17.41 pp |
| 2025 | Valuation | COST, AZO, HD | -7.54% | 22.08% | -29.62 pp |
| 2025 | Quality | TGT, COST, WMT | +12.32% | 22.08% | -9.76 pp |
| 2025 | Overall | COST, TGT, WMT | +12.32% | 22.08% | -9.76 pp |

## Four-period summary

The arithmetic averages and medians below summarize four separate sequential one-year periods; they are not a compounded portfolio track record.

| Strategy | Average return | Median return | Periods beating SPY |
|---|---:|---:|---:|
| Risk | +12.13% | +13.24% | 1 of 4 |
| Valuation | +14.01% | +19.78% | 2 of 4 |
| Quality | +19.57% | +15.91% | 2 of 4 |
| Overall | +18.23% | +13.23% | 1 of 4 |
| SPY | +19.91% | +20.19% | — |

The harmonized Overall strategy averaged **+18.23%**, versus **+19.91%** for SPY, an average difference of approximately **−1.69 percentage points**. It beat SPY in one of four periods. The largest change from the earlier comparison is July 2025, where the consistent operating-income EBIT scenario changes the Overall basket to COST/TGT/WMT and its return to +12.32%.

## Scope and limitations

- Debt for SNOA and enterprise value uses short-term borrowings + current maturities + long-term debt. Finance and operating lease liabilities are excluded from the debt measure.
- EBIT for Earnings Yield, ROC and Altman Z uses filed operating income, or AutoZone's filed operating profit. This is a consistent filing proxy, not authenticated parity with the historical Yahoo EBIT field.
- Existing NWC/TA, STA, CFOA, BM, MS, MG, share counts, market capitalizations, liabilities and Yahoo adjusted-close returns are retained. The normalized source file now includes verified current/noncurrent finance lease liabilities and filing evidence for the zero preferred-stock balances. Finance leases remain excluded from ordinary debt; the preferred-stock evidence register flags the two presentation-based cases.
- Percentiles are within the same six current-universe companies. The fixed six-company current-universe sample has survivorship/current-universe bias; four periods are far too few to establish predictive power. This is not evidence that the factors predict future returns.
- No transaction costs, slippage, taxes or rebalancing are included. This is research, not investment advice.

See [HARMONIZED_FACTOR_RESULTS.csv](HARMONIZED_FACTOR_RESULTS.csv) for the 24 company/snapshot rows and [HARMONIZED_STRATEGY_COMPARISON.csv](HARMONIZED_STRATEGY_COMPARISON.csv) for exact strategy-period returns.
