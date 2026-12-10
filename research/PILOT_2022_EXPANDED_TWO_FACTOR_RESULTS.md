# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 26 current-app US companies — the original six-company pilot plus 20 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 26 companies. The two percentiles are equally weighted.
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
| 1 | FIGS | 74.08% | -24.38% | 96.15 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 92.31 | -34.41% |
| 3 | AOUT | 42.05% | -4.37% | 75.00 | -6.81% |
| 4 | GROV | 39.30% | -4.83% | 75.00 | -91.72% |
| 5 | GIFT | 8.94% | -148.72% | 69.23 | 233.33% |
| 6 | CPNG | 10.33% | -13.10% | 67.31 | 15.29% |
| 7 | CATO | 17.60% | -3.62% | 59.62 | -22.85% |
| 8 | BURL | 8.46% | -5.99% | 55.77 | 15.23% |
| 9 | AAP | 8.98% | -4.07% | 51.92 | -57.82% |
| 10 | RVLV | 58.20% | 7.81% | 51.92 | -36.53% |
| 11 | ANF | 16.76% | -0.26% | 50.00 | 117.05% |
| 12 | BARK | 59.79% | 23.97% | 50.00 | 2.22% |
| 13 | COST | 0.11% | -6.54% | 50.00 | 12.20% |
| 14 | ROST | 23.89% | -0.12% | 50.00 | 57.66% |
| 15 | PTON | 35.11% | 1.13% | 50.00 | -10.30% |
| 16 | HVT | 14.38% | -0.94% | 48.08 | 36.21% |
| 17 | AZO | -6.58% | -9.29% | 46.15 | 14.99% |
| 18 | FLXS | 43.40% | 18.78% | 46.15 | 11.08% |
| 19 | LOW | 0.88% | -3.74% | 42.31 | 29.34% |
| 20 | AEO | 14.63% | 3.06% | 38.46 | 9.22% |
| 21 | DG | 1.23% | -1.77% | 38.46 | -30.25% |
| 22 | WMT | -2.58% | -4.18% | 38.46 | 31.09% |
| 23 | BBW | 12.25% | 7.20% | 32.69 | 45.77% |
| 24 | TGT | -0.32% | -3.12% | 32.69 | -2.84% |
| 25 | HD | 0.50% | -0.19% | 28.85 | 14.12% |
| 26 | SGU | -14.41% | 2.21% | 13.46 | 48.75% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. The most recent additions are AAP, ANF and AEO, each with five reported statement inputs.
- Some companies have different fiscal year ends. The latest annual financial statements filed before July 1, 2022 are used; no later filings are used for this snapshot.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 26-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
