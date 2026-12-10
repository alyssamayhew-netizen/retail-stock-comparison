# Final backtest scope and results

Updated December 10, 2026. This note is the concise guide to what the research branch can demonstrate and what it does not claim.

## What is complete

1. **Original-cohort eligibility audit:** 130 of 130 original companies have a July 1, 2022 filing-date and tradability audit. The audit is not repeated here for later snapshots.
2. **Expanded July 2022 two-factor study:** 140 companies (the original 130 plus 10 additions) were ranked using NWC / Total Assets and STA. The top three were FIGS, RENT and DIBS. Their equal-weight one-year return was **−27.23%**, compared with **+18.31%** for SPY, or **−45.54 percentage points** relative to the benchmark.
3. **Six-company full-factor pilot:** WMT, TGT, HD, LOW, COST and AZO have ten-factor scores, percentile ranks, Risk / Valuation / Quality / Overall strategies and one-year forward returns for four annual snapshots (July 2022 through July 2025). The four-period arithmetic average for the Overall strategy was **+18.23%**, compared with **+19.91%** for SPY. Overall beat SPY in one of four periods. These averages are not compounded returns.
4. **Original 130-company annual return panel:** 520 company-year rows cover four July-to-July periods. 506 company returns are usable; 14 rows are intentionally blank pending historical ticker/security identity review. These are individual-stock returns, not factor-selected portfolio returns.
5. **SEC input extraction diagnostic:** the pipeline now extracts 20 candidate input groups for 124 non-pilot companies across four snapshots (9,920 company-snapshot-input rows). The latest extraction preserves native units; the shares-outstanding group contains 376 extracted candidate rows labeled in shares and 120 missing rows. These are candidates requiring issuer-level accounting review, not approved factor inputs.

## How to present the work

The Back Office separates three different evidence layers:

- **140-company 2022 two-factor study:** the broadest completed cross-sectional ranking.
- **Six-company four-snapshot full-factor pilot:** the only completed ten-factor multi-year strategy backtest.
- **130-company annual return panel:** broad individual-stock performance context, without full factor scores for all 130 companies.

Do not describe the annual return panel or SEC extraction diagnostic as a completed 130-company ten-factor backtest.

## Model definitions

The full-factor pilot uses these category weights:

- Risk: NWC / Total Assets 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%.
- Valuation: Book-to-Market 50%, Earnings Yield 50%.
- Quality: Return on Capital 40%, Margin Stability 30%, Margin Growth 30%.
- Overall: equal weighting of Risk, Valuation and Quality scores.

The expanded 2022 study is a reduced model with only NWC / Total Assets and STA. Do not conflate its ranking with the ten-factor pilot.

## Limitations to disclose

- The six-company full-factor pilot is a small sample drawn from the current app universe and has survivorship/current-universe bias. Four annual periods do not establish predictive power or statistical significance.
- Six-company percentile scores are relative to those six names, not the full retail peer universe.
- The 2022 expanded two-factor study is a separate one-period test. Its one-year result underperformed SPY.
- The 130-company return panel includes 14 unresolved historical security identity rows. Those returns remain blank rather than substituting a potentially incorrect ticker history.
- SEC CompanyFacts candidate tags and extracted values still require issuer-level checks for accounting meaning, filing date, period, unit, and debt/lease treatment before they can be used in a full factor model.
- Historical market data from Yahoo Finance is unofficial and may be revised. Transaction costs, slippage and taxes are not modelled.

## Key files

- `PILOT_2022_EXPANDED_TWO_FACTOR_RESULTS.csv` — 140-company 2022 ranking and returns.
- `HARMONIZED_FACTOR_RESULTS.csv` and `MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv` — six-company full-factor pilot.
- `ORIGINAL_130_COMPANY_ANNUAL_BACKTEST_RETURNS.csv` — 520-row individual-company return panel.
- `POINT_IN_TIME_FILING_DATE_AUDIT.csv` — original 130-company July 2022 eligibility audit.
- `ORIGINAL_130_SEC_SELECTED_ANNUAL_INPUT_CANDIDATES.csv` — 9,920-row SEC extraction diagnostic output.

This is an exploratory school research project, not investment advice or a claim of a validated predictive strategy.
