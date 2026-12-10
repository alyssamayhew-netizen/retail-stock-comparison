# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 16 current-app US companies — the original six-company pilot plus ten additional retailers: BURL, BARK, BBW, CATO, CPNG, DG, GIFT, GROV, HVT and PTON.
- Snapshot: July 1, 2022. The ten additional companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 16 companies. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **GROV, CPNG, GIFT**
- Equal-weight top-three return: **52.30%**
- Median return among the three selected companies: **15.29%**
- SPY return: **18.31%**
- Difference versus SPY: **33.99 percentage points**

The arithmetic average should be read alongside the median because a small number of extreme company returns can dominate a concentrated three-stock portfolio.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | GROV | 39.30% | -4.83% | 81.25 | -91.72% |
| 2 | CPNG | 10.33% | -13.10% | 78.13 | 15.29% |
| 3 | GIFT | 8.94% | -148.72% | 78.13 | 233.33% |
| 4 | CATO | 17.60% | -3.62% | 65.63 | -22.85% |
| 5 | BURL | 8.46% | -5.99% | 62.50 | 15.23% |
| 6 | BARK | 59.79% | 23.97% | 53.13 | 2.22% |
| 7 | COST | 0.11% | -6.54% | 53.13 | 12.20% |
| 8 | HVT | 14.38% | -0.94% | 53.13 | 36.21% |
| 9 | PTON | 35.11% | 1.13% | 53.13 | -10.30% |
| 10 | AZO | -6.58% | -9.29% | 46.88 | 14.99% |
| 11 | LOW | 0.88% | -3.74% | 46.88 | 29.34% |
| 12 | BBW | 12.25% | 7.20% | 40.63 | 45.77% |
| 13 | DG | 1.23% | -1.77% | 40.63 | -30.25% |
| 14 | WMT | -2.58% | -4.18% | 37.50 | 31.09% |
| 15 | TGT | -0.32% | -3.12% | 31.25 | -2.84% |
| 16 | HD | 0.50% | -0.19% | 28.13 | 14.12% |

## Data and limitations

- The ten additional companies' input figures are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. The latest additions are HVT and DG, each with five reported FY2021 figures.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 16-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
