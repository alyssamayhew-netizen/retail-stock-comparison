# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 38 current-app US companies — the original six-company pilot plus 32 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from company filings or results releases available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 38 companies. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **BARK, FLXS, RVLV**
- Equal-weight top-three return: **-7.74%**
- Median return among the three selected companies: **2.22%**
- SPY return: **18.31%**
- Difference versus SPY: **-26.05 percentage points**

The arithmetic average should be read alongside the median because a small number of extreme company returns can dominate a concentrated three-stock portfolio.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | BARK | 59.79% | 23.97% | 98.68 | 2.22% |
| 2 | FLXS | 43.40% | 18.78% | 93.42 | 11.08% |
| 3 | RVLV | 58.20% | 7.81% | 92.11 | -36.53% |
| 4 | KMX | 17.09% | 14.05% | 84.21 | -11.34% |
| 5 | CWH | 15.68% | 11.16% | 80.26 | 49.26% |
| 6 | PTON | 35.11% | 1.13% | 80.26 | -10.30% |
| 7 | ROST | 23.89% | -0.12% | 76.32 | 57.66% |
| 8 | AEO | 14.63% | 3.06% | 73.68 | 9.22% |
| 9 | BBW | 12.25% | 7.20% | 72.37 | 45.77% |
| 10 | ANF | 16.76% | -0.26% | 69.74 | 117.05% |
| 11 | AOUT | 42.05% | -4.37% | 61.84 | -6.81% |
| 12 | CATO | 17.60% | -3.62% | 61.84 | -22.85% |
| 13 | TJX | 9.80% | 0.79% | 61.84 | 52.87% |
| 14 | HVT | 14.38% | -0.94% | 61.84 | 36.21% |
| 15 | TSCO | 15.26% | -1.82% | 60.53 | 14.64% |
| 16 | GROV | 39.30% | -4.83% | 57.89 | -91.72% |
| 17 | FIVE | 11.03% | -1.70% | 56.58 | 73.00% |
| 18 | FIGS | 74.08% | -24.38% | 53.95 | -14.18% |
| 19 | DLTR | 6.60% | -0.48% | 51.32 | -5.63% |
| 20 | HD | 0.50% | -0.19% | 50.00 | 14.12% |
| 21 | RENT | 43.78% | -37.88% | 48.68 | -34.41% |
| 22 | DG | 1.23% | -1.77% | 46.05 | -30.25% |
| 23 | AAP | 8.98% | -4.07% | 43.42 | -57.82% |
| 24 | SGU | -14.41% | 2.21% | 42.11 | 48.75% |
| 25 | LOW | 0.88% | -3.74% | 38.16 | 29.34% |
| 26 | KSS | 11.54% | -8.85% | 36.84 | -7.37% |
| 27 | TGT | -0.32% | -3.12% | 36.84 | -2.84% |
| 28 | AN | -2.77% | -2.85% | 34.21 | 45.03% |
| 29 | BURL | 8.46% | -5.99% | 34.21 | 15.23% |
| 30 | CPNG | 10.33% | -13.10% | 30.26 | 15.29% |
| 31 | WMT | -2.58% | -4.18% | 28.95 | 31.09% |
| 32 | BBY | -0.77% | -4.56% | 27.63 | 28.97% |
| 33 | COST | 0.11% | -6.54% | 26.32 | 12.20% |
| 34 | GIFT | 8.94% | -148.72% | 22.37 | 233.33% |
| 35 | CASY | -3.26% | -8.15% | 17.11 | 31.25% |
| 36 | BJ | -8.56% | -7.14% | 15.79 | -1.24% |
| 37 | AZO | -6.58% | -9.29% | 11.84 | 14.99% |
| 38 | ORLY | -11.69% | -8.90% | 10.53 | 48.89% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source URLs, source locations, units, and treatment labels. The latest batch adds KMX, BJ, DLTR and KSS with five reported statement inputs each.
- The latest annual financial statements/results releases used for this batch were available before July 1, 2022. Fiscal year ends differ by company. The DLTR source is a company results release that labels the January 29, 2022 balance sheet as unaudited.
- KMX operating cash flow is negative in the reported cash-flow statement; its financing-related receivable activity can make this figure unusual relative to a conventional retailer.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 38-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
