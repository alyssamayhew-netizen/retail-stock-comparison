# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 30 current-app US companies — the original six-company pilot plus 24 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 30 companies. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **FIGS, RENT, AOUT**
- Equal-weight top-three return: **-18.47%**
- Median return among the three selected companies: **-14.18%**
- SPY return: **18.31%**
- Difference versus SPY: **-36.77 percentage points**

The arithmetic average should be read alongside the median because a small number of extreme company returns can dominate a concentrated three-stock portfolio.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | FIGS | 74.08% | -24.38% | 96.67 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 93.33 | -34.41% |
| 3 | AOUT | 42.05% | -4.37% | 75.00 | -6.81% |
| 4 | GROV | 39.30% | -4.83% | 75.00 | -91.72% |
| 5 | GIFT | 8.94% | -148.72% | 71.67 | 233.33% |
| 6 | CPNG | 10.33% | -13.10% | 70.00 | 15.29% |
| 7 | CATO | 17.60% | -3.62% | 61.67 | -22.85% |
| 8 | BURL | 8.46% | -5.99% | 56.67 | 15.23% |
| 9 | AAP | 8.98% | -4.07% | 53.33 | -57.82% |
| 10 | RVLV | 58.20% | 7.81% | 53.33 | -36.53% |
| 11 | COST | 0.11% | -6.54% | 51.67 | 12.20% |
| 12 | PTON | 35.11% | 1.13% | 51.67 | -10.30% |
| 13 | ROST | 23.89% | -0.12% | 51.67 | 57.66% |
| 14 | ANF | 16.76% | -0.26% | 51.67 | 117.05% |
| 15 | BARK | 59.79% | 23.97% | 50.00 | 2.22% |
| 16 | AZO | -6.58% | -9.29% | 48.33 | 14.99% |
| 17 | HVT | 14.38% | -0.94% | 48.33 | 36.21% |
| 18 | FLXS | 43.40% | 18.78% | 46.67 | 11.08% |
| 19 | CASY | -3.26% | -8.15% | 46.67 | 31.25% |
| 20 | ORLY | -11.69% | -8.90% | 45.00 | 48.89% |
| 21 | LOW | 0.88% | -3.74% | 45.00 | 29.34% |
| 22 | WMT | -2.58% | -4.18% | 41.67 | 31.09% |
| 23 | AEO | 14.63% | 3.06% | 40.00 | 9.22% |
| 24 | DG | 1.23% | -1.77% | 40.00 | -30.25% |
| 25 | TGT | -0.32% | -3.12% | 36.67 | -2.84% |
| 26 | CWH | 15.68% | 11.16% | 36.67 | 49.26% |
| 27 | BBW | 12.25% | 7.20% | 35.00 | 45.77% |
| 28 | HD | 0.50% | -0.19% | 31.67 | 14.12% |
| 29 | AN | -2.77% | -2.85% | 31.67 | 45.03% |
| 30 | SGU | -14.41% | 2.21% | 13.33 | 48.75% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. The latest batch adds AN, CWH, CASY and ORLY with five reported statement inputs each.
- Casey's fiscal 2022 annual report was filed in June 2022, before the July 1, 2022 snapshot. The other new companies use FY2021 annual statements filed before the snapshot.
- Some companies have different fiscal year ends. The latest annual financial statements filed before July 1, 2022 are used; no later filings are used for this snapshot.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 30-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
