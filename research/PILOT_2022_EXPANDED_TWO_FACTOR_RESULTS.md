# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 23 current-app US companies — the original six-company pilot plus 17 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 23 companies. The two percentiles are equally weighted.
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
| 1 | FIGS | 74.08% | -24.38% | 95.65 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 91.30 | -34.41% |
| 3 | AOUT | 42.05% | -4.37% | 71.74 | -6.81% |
| 4 | GIFT | 8.94% | -148.72% | 71.74 | 233.33% |
| 5 | GROV | 39.30% | -4.83% | 71.74 | -91.72% |
| 6 | CPNG | 10.33% | -13.10% | 67.39 | 15.29% |
| 7 | BURL | 8.46% | -5.99% | 56.52 | 15.23% |
| 8 | CATO | 17.60% | -3.62% | 56.52 | -22.85% |
| 9 | RVLV | 58.20% | 7.81% | 52.17 | -36.53% |
| 10 | BARK | 59.79% | 23.97% | 50.00 | 2.22% |
| 11 | COST | 0.11% | -6.54% | 50.00 | 12.20% |
| 12 | ROST | 23.89% | -0.12% | 47.83 | 57.66% |
| 13 | HVT | 14.38% | -0.94% | 47.83 | 36.21% |
| 14 | PTON | 35.11% | 1.13% | 47.83 | -10.30% |
| 15 | AZO | -6.58% | -9.29% | 45.65 | 14.99% |
| 16 | FLXS | 43.40% | 18.78% | 45.65 | 11.08% |
| 17 | LOW | 0.88% | -3.74% | 43.48 | 29.34% |
| 18 | DG | 1.23% | -1.77% | 39.13 | -30.25% |
| 19 | WMT | -2.58% | -4.18% | 36.96 | 31.09% |
| 20 | BBW | 12.25% | 7.20% | 34.78 | 45.77% |
| 21 | TGT | -0.32% | -3.12% | 32.61 | -2.84% |
| 22 | HD | 0.50% | -0.19% | 30.43 | 14.12% |
| 23 | SGU | -14.41% | 2.21% | 13.04 | 48.75% |

## Data and limitations

- Historical financial inputs for the expanded sample are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. The seven latest additions are AOUT, FIGS, FLXS, RENT, ROST, RVLV and SGU, each with five reported statement inputs.
- Some companies have different fiscal year ends. The latest annual financial statements filed before July 1, 2022 are used; no later filings are used for this snapshot.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 23-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
