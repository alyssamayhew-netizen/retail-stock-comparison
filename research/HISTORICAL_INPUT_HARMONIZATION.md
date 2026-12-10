# Historical input harmonization — four six-stock snapshots

## Decision

The four snapshots are recalculated with one consistent filing-based convention:

- **Debt for SNOA and enterprise value:** short-term borrowings + current maturities of long-term debt + long-term debt. Finance lease liabilities and operating lease liabilities are excluded from this debt measure in every snapshot.
- **EBIT for Earnings Yield, ROC and Altman Z:** filed operating income; AutoZone's comparable filed line is labelled operating profit. This is the consistent candidate for the legacy Yahoo/yfinance EBIT mapping, but it is still a filing proxy, not proof of exact historical Yahoo parity.
- **Other inputs:** existing NWC/TA, STA, CFOA, book-to-market, gross-margin stability/growth and forward-return observations are retained. Existing factor weights, rank directions, six-stock universe, top-three selection and equal weighting are unchanged.

This harmonizes the two inconsistent inputs; it is not a full re-audit of every financial statement line or every source price.

## What changed

- July 2022 Walmart debt falls from the prior lease-inclusive $42,831m candidate to ordinary debt of $38,077m. Costco falls from $8,584m to $7,532m. Other 2022 companies retain their prior debt-only component sums.
- July 2023 Walmart's ordinary debt is $39,212m; its separately captured finance lease obligations are excluded from scoring debt. Other 2023 debt calculations already used ordinary debt only.
- July 2024 calculations already used ordinary debt only; no debt-score change is introduced.
- July 2025 keeps ordinary debt only. EBIT is changed to the filed operating-income/profit candidate for all six issuers. This replaces the mixed current pilot definitions for Target, Home Depot and Costco.
- Lease fields are retained separately in the normalized input file where earlier source extracts contained them. Where lease amounts were not present in the existing source extract, the status is explicitly marked as not captured; blank is not interpreted as a verified zero.
- Preferred stock remains zero for 2022–2024 because that was the prior pilot calculation assumption; those years are marked as an inherited assumption rather than newly filing-verified. 2025 zero values are explicitly present in the factor source inputs.

## Recalculated strategy results

| Snapshot | Strategy | Top three | Return | SPY | Difference |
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

## Average and median across four sequential one-year periods

| Strategy | Average return | Median return | Periods beating SPY |
|---|---:|---:|---:|
| Risk | +12.13% | +13.24% | 1 of 4 |
| Valuation | +14.01% | +19.78% | 2 of 4 |
| Quality | +19.57% | +15.91% | 2 of 4 |
| Overall | +18.23% | +13.23% | 1 of 4 |

The harmonized Overall strategy averages **18.23%**, compared with an average SPY return of **19.91%**. It beats SPY in 1 of four periods. These are arithmetic summaries of separate one-year holding periods, not a compounded portfolio track record.

## EBIT mapping detail for July 2025

The filed operating-income/profit candidates are WMT $29,348m; TGT $5,566m; HD $21,526m; LOW $10,466m; COST $9,285m; AZO $3,788.708m. The previous pilot used $5,672m for TGT, $21,727m for HD and $9,909m for COST, so their EY, ROC, Altman Z values and resulting ranks change.

## Important caveats

- Yahoo's historical EBIT row is not archived for all four snapshot dates. Operating income/profit is a consistent, defensible proxy, but provider parity remains unverified. Yahoo's newer financial-statement methodology may differ.
- Finance lease current and noncurrent liabilities have now been verified against all 24 selected 10-Ks and captured in `PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv`. The amounts are retained separately but excluded from the ordinary-debt measure. This is not a complete lease-accounting restatement.
- Preferred stock is now checked against all 24 selected 10-Ks and remains zero throughout. The verification register distinguishes explicit no-shares statements from presentation-based zeros (Walmart FY2022 and Home Depot).
- Debt line-item classifications can differ by issuer. The normalized source columns document the component sum, but this work does not independently re-audit every filing footnote.
- The fixed six-company sample has current-universe/survivorship bias; percentiles are only among those six names. Four annual periods are far too few to establish predictive power or statistical significance.
- Existing STA, CFOA, MS and MG histories, market capitalization, point-in-time share counts, liabilities and Yahoo adjusted-close returns are retained rather than rebuilt.
- No transaction costs, slippage, taxes, cash drag or rebalancing are modelled. This is research, not investment advice.

## Files

- `HARMONIZED_POINT_IN_TIME_INPUTS.csv`: 24 normalized company/snapshot input rows, including debt components, verified current/noncurrent finance leases, preferred-stock evidence, EBIT source notes and recalculated ratios.
- `PREFERRED_STOCK_LEASE_VERIFICATION.md` and `PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv`: filing-level verification for all 24 selected 10-Ks.
- `HARMONIZED_FACTOR_RESULTS.csv`: 24 recalculated factor and score rows, with prior SNOA/EY/ROC/Altman Z values retained for comparison.
- `HARMONIZED_STRATEGY_COMPARISON.csv`: 16 strategy-period results.
- `harmonize_historical_inputs.py`: reproducible calculation script.
