# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 140 current-app US companies — the original six-company pilot plus 134 additional retailers.
- Snapshot: July 1, 2022. **Point-in-time eligibility rule:** use the latest annual financial statements actually filed or publicly released no later than June 30, 2022. Fiscal year-end alone is not sufficient. When a newer fiscal-year report was not yet public by the cutoff, use the latest older report that was public. Never use a later filing to backfill a historical snapshot.
- Each newly added issuer's 10-K filing date was checked against the cutoff. All ten issuers in the latest batch had qualifying filings by June 30, 2022.
- Factors: NWC / Total Assets = (Current Assets − Current Liabilities) / Total Assets (higher is better); STA = (Net Income − Operating Cash Flow) / Total Assets (lower is better).
- Each factor is converted to a cross-sectional percentile across the 140-company sample. Ties receive average ranks; factor percentiles are averaged equally. Score ties are ordered alphabetically by ticker.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.
- For LOVE, values are the original amounts published in its March 30, 2022 filing, not figures retrospectively revised in later filings. This preserves the information set available at the snapshot.

## Result

- Top three by two-factor score: **FIGS, RENT, DBGI**
- Equal-weight top-three return: **-48.44%**
- Median return among the three selected companies: **-96.74%**
- SPY return: **18.31%**
- Difference versus SPY: **-66.75 percentage points**

The portfolio result is a simple arithmetic average of the three company returns. It should be read alongside the median because a concentrated three-stock portfolio can be sensitive to individual observations.

## Latest batch: ten added companies

All figures below are USD millions (rounded to three decimals); source records preserve underlying USD amounts. Every source report was publicly filed by June 30, 2022.

| Ticker | Fiscal period end | Current assets ($m) | Current liabilities ($m) | Total assets ($m) | Net income ($m) | Operating cash flow ($m) | NWC/TA | STA | Forward return |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BNED | 2022-04-30 | 532.602 | 415.320 | 1071.553 | -68.857 | 1.161 | 10.01% | -6.54% | -45.08% |
| BRLT | 2021-12-31 | 205.991 | 92.843 | 217.731 | 26.256 | 46.078 | 51.05% | -9.11% | -11.95% |
| DBGI | 2021-12-31 | 4.776 | 35.047 | 36.485 | -32.358 | -14.218 | -82.97% | -49.72% | -96.74% |
| ELA | 2021-12-31 | 34.367 | 9.797 | 59.267 | 10.049 | 2.805 | 41.46% | 12.22% | 0.28% |
| ESCA | 2021-12-25 | 171.055 | 48.193 | 251.798 | 24.405 | 0.939 | 48.79% | 9.32% | 13.02% |
| HOUR | 2021-12-31 | 18.726 | 16.163 | 18.817 | 4.784 | 7.764 | 13.62% | -15.84% | -34.65% |
| LIVE | 2021-09-30 | 98.790 | 64.960 | 211.738 | 31.017 | 29.188 | 15.03% | 0.86% | 3.39% |
| LOVE | 2022-01-30 | 225.158 | 118.779 | 371.579 | 45.900 | 34.018 | 28.63% | 3.20% | -8.01% |
| LVLU | 2022-01-02 | 49.093 | 43.146 | 113.776 | 2.045 | 26.896 | 5.23% | -21.84% | -76.18% |
| SPWH | 2022-01-29 | 467.470 | 284.406 | 840.581 | 108.470 | -21.626 | 21.78% | 15.48% | -43.03% |

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | FIGS | 74.08% | -24.38% | 98.57 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 95.36 | -34.41% |
| 3 | DBGI | -82.97% | -49.72% | 94.64 | -96.74% |
| 4 | DIBS | 74.73% | -8.61% | 92.86 | -33.10% |
| 5 | SONO | 42.27% | -8.31% | 86.43 | -9.38% |
| 6 | RMCF | 36.03% | -11.90% | 85.71 | -22.96% |
| 7 | TDUP | 38.52% | -7.81% | 83.21 | -1.96% |
| 8 | MOV | 52.87% | -5.03% | 80.36 | -3.65% |
| 9 | DLTH | 20.66% | -12.11% | 79.64 | -34.85% |
| 10 | UAA | 37.79% | -6.11% | 78.57 | -13.53% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source URLs, source locations, units, treatment labels, and confidence. This batch adds DBGI, LVLU, HOUR, LIVE, ELA, BRLT, LOVE, SPWH, BNED and ESCA, with five inputs each.
- Point-in-time screening is based on filing/publication date, not fiscal period end. BNED's FY2022 report filed June 29, 2022 qualifies; Scholastic's later FY2022 filing on July 21, 2022 would not.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 140-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
