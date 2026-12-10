# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 34 current-app US companies — the original six-company pilot plus 28 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 34 companies. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **FIGS, RENT, GROV**
- Equal-weight top-three return: **-46.77%**
- Median return among the three selected companies: **-34.41%**
- SPY return: **18.31%**
- Difference versus SPY: **-65.08 percentage points**

The arithmetic average should be read alongside the median because a small number of extreme company returns can dominate a concentrated three-stock portfolio.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | FIGS | 74.08% | -24.38% | 97.06 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 94.12 | -34.41% |
| 3 | GROV | 39.30% | -4.83% | 77.94 | -91.72% |
| 4 | AOUT | 42.05% | -4.37% | 76.47 | -6.81% |
| 5 | GIFT | 8.94% | -148.72% | 70.59 | 233.33% |
| 6 | CPNG | 10.33% | -13.10% | 70.59 | 15.29% |
| 7 | CATO | 17.60% | -3.62% | 64.71 | -22.85% |
| 8 | BURL | 8.46% | -5.99% | 57.35 | 15.23% |
| 9 | TSCO | 15.26% | -1.82% | 55.88 | 14.64% |
| 10 | ANF | 16.76% | -0.26% | 52.94 | 117.05% |
| 11 | AAP | 8.98% | -4.07% | 52.94 | -57.82% |
| 12 | RVLV | 58.20% | 7.81% | 52.94 | -36.53% |
| 13 | COST | 0.11% | -6.54% | 52.94 | 12.20% |
| 14 | ROST | 23.89% | -0.12% | 52.94 | 57.66% |
| 15 | PTON | 35.11% | 1.13% | 51.47 | -10.30% |
| 16 | BARK | 59.79% | 23.97% | 50.00 | 2.22% |
| 17 | AZO | -6.58% | -9.29% | 48.53 | 14.99% |
| 18 | HVT | 14.38% | -0.94% | 48.53 | 36.21% |
| 19 | FIVE | 11.03% | -1.70% | 47.06 | 73.00% |
| 20 | FLXS | 43.40% | 18.78% | 47.06 | 11.08% |
| 21 | CASY | -3.26% | -8.15% | 47.06 | 31.25% |
| 22 | LOW | 0.88% | -3.74% | 45.59 | 29.34% |
| 23 | BBY | -0.77% | -4.56% | 45.59 | 28.97% |
| 24 | ORLY | -11.69% | -8.90% | 45.59 | 48.89% |
| 25 | WMT | -2.58% | -4.18% | 41.18 | 31.09% |
| 26 | AEO | 14.63% | 3.06% | 39.71 | 9.22% |
| 27 | DG | 1.23% | -1.77% | 39.71 | -30.25% |
| 28 | CWH | 15.68% | 11.16% | 38.24 | 49.26% |
| 29 | TGT | -0.32% | -3.12% | 38.24 | -2.84% |
| 30 | TJX | 9.80% | 0.79% | 36.76 | 52.87% |
| 31 | BBW | 12.25% | 7.20% | 35.29 | 45.77% |
| 32 | AN | -2.77% | -2.85% | 32.35 | 45.03% |
| 33 | HD | 0.50% | -0.19% | 30.88 | 14.12% |
| 34 | SGU | -14.41% | 2.21% | 11.76 | 48.75% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. The latest batch adds BBY, TJX, FIVE and TSCO with five reported statement inputs each.
- The latest annual financial statements used for this batch were filed before July 1, 2022. Fiscal year ends differ by company.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 34-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
