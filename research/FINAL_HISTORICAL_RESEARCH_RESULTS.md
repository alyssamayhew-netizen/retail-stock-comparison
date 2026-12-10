# Final historical research results — submission scope

**Research branch:** `research/sec-pit-diagnostics`  
**Status:** A usable, bounded research deliverable. The full 130-company, four-year ten-factor backtest is not complete and is not represented as complete.

## Executive summary

The project has three distinct completed research outputs:

1. **Expanded July 2022 two-factor study:** 140 companies (the original 130-company cohort plus 10 additions), ranked using NWC / Total Assets and STA. The equal-weight top-three portfolio returned **-27.23%** over the following year, versus **+18.31%** for SPY, an underperformance of **45.54 percentage points**.
2. **Six-company, four-snapshot full-factor pilot:** 24 company/snapshot factor rows and 16 strategy-period comparisons across July 2022, 2023, 2024 and 2025. The harmonized Overall strategy averaged **+18.23%** per one-year period versus **+19.91%** for SPY, beating SPY in **1 of 4** periods. These are arithmetic averages of separate holding periods, not a compounded track record.
3. **Original 130-company audit and return panel:** the July 2022 filing/tradability audit covers all 130 original issuers. The annual return panel contains **520 company-period rows**, of which **506 have usable returns**; 14 remain blank for historical ticker/security identity review.

## Expanded 2022 two-factor study

- Snapshot: July 1, 2022; financial information screened to the June 30, 2022 availability cutoff.
- Universe: 140 companies; 130 original cohort issuers plus 10 additional companies.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Ranking: cross-sectional percentiles, equal-weighted; top three equally weighted.
- Top three: FIGS (**-14.18%**), RENT (**-34.41%**) and DIBS (**-33.10%**).
- Portfolio: **-27.23%**; SPY: **+18.31%**; relative result: **-45.54 pp**.
- 136 of 140 rows have a forward return; unresolved security identity rows are not assigned a return.

This result is evidence about this particular historical sample, not proof that the factors will or will not work in other periods.

## Six-company full-factor pilot

The pilot uses WMT, TGT, HD, LOW, COST and AZO across four annual snapshots. It calculates Risk, Valuation, Quality and Overall scores, selects the top three for each strategy, and compares equal-weight one-year returns with SPY.

| Snapshot | Overall top three | Portfolio | SPY |
|---|---|---:|---:|
| 2022 | AZO, COST, HD | +13.77% | +18.31% |
| 2023 | TGT, COST, WMT | +34.14% | +24.60% |
| 2024 | COST, TGT, WMT | +12.69% | +14.67% |
| 2025 | COST, TGT, WMT | +12.32% | +22.08% |

Across the four periods, Overall averaged **+18.23%** and SPY averaged **+19.91%**. The six-company sample is small and subject to current-universe/survivorship bias.

## Original 130-company coverage

- Filing/tradability audit: 130 of 130 original cohort issuers.
- Return panel: 520 rows (130 companies × four annual periods).
- Usable company returns: 506; 14 rows are withheld for historical ticker/security identity review.
- Full ten-factor scoring across all 130 companies and four years: **not complete**. Only the six-company pilot has completed full-factor scoring across all four snapshots.
- The 140-company two-factor analysis is a separate July 2022 study; it is not a substitute for the full ten-factor backtest.

## Method and limitations

- Returns use retrieved Yahoo Finance adjusted-close observations and are unofficial/revisable.
- Historical filing availability is screened for the stated snapshot; candidate SEC CompanyFacts values are not automatically treated as validated financial inputs.
- Historical ticker changes and relistings are not silently mapped to current symbols. The 14 affected company-period returns remain blank pending identity review.
- The six-company pilot uses a consistent operating-income/profit proxy for EBIT and a debt-only convention that excludes lease liabilities; see `HISTORICAL_INPUT_HARMONIZATION.md` for the mapping and evidence.
- The six-company cross-sectional percentiles are calculated only among those six names, not the full retailer universe.
- No transaction costs, slippage, taxes, cash drag or rebalancing costs are included.
- Four annual periods and a six-company sample are insufficient to establish statistical significance or predictive power.

## App location

The research-branch Back Office page displays:
- the six-company ten-factor pilot and all four strategy comparisons;
- the complete 140-company July 2022 two-factor ranking and its top-three outcome;
- the original 130-company audit/return coverage, company-level return history and identity-review flags.

The research branch is separate from `main`; these research changes have not been merged into the live app.

## Main supporting files

- `pages/2_The_Back_Office.py`
- `research/PILOT_2022_EXPANDED_TWO_FACTOR_RESULTS.csv`
- `research/HARMONIZED_FACTOR_RESULTS.csv`
- `research/HARMONIZED_STRATEGY_COMPARISON.csv`
- `research/HISTORICAL_INPUT_HARMONIZATION.md`
- `research/ORIGINAL_130_COMPANY_ANNUAL_BACKTEST_RETURNS.csv`
- `research/POINT_IN_TIME_FILING_DATE_AUDIT.csv`
