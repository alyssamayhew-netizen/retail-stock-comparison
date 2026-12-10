# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 42 current-app US companies — the original six-company pilot plus 36 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from company filings or results releases available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 42 companies, with higher NWC/TA and lower STA receiving higher percentiles. The two percentiles are equally weighted.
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
| 1 | FIGS | 74.08% | -24.38% | 97.62 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 95.24 | -34.41% |
| 3 | GROV | 39.30% | -4.83% | 77.38 | -91.72% |
| 4 | AOUT | 42.05% | -4.37% | 76.19 | -6.81% |
| 5 | CPNG | 10.33% | -13.10% | 72.62 | 15.29% |
| 6 | GIFT | 8.94% | -148.72% | 72.62 | 233.33% |
| 7 | KSS | 11.54% | -8.85% | 70.24 | -7.37% |
| 8 | CATO | 17.60% | -3.62% | 64.29 | -22.85% |
| 9 | DKS | 26.48% | -1.07% | 59.52 | 75.54% |
| 10 | M | 7.63% | -7.29% | 58.33 | -4.96% |
| 11 | BURL | 8.46% | -5.99% | 55.95 | 15.23% |
| 12 | TSCO | 15.26% | -1.82% | 55.95 | 14.64% |
| 13 | RVLV | 58.20% | 7.81% | 53.57 | -36.53% |
| 14 | PTON | 35.11% | 1.13% | 52.38 | -10.30% |
| 15 | AAP | 8.98% | -4.07% | 52.38 | -57.82% |
| 16 | GAP | 8.53% | -4.33% | 52.38 | 13.49% |
| 17 | ROST | 23.89% | -0.12% | 52.38 | 57.66% |
| 18 | ANF | 16.76% | -0.26% | 51.19 | 117.05% |
| 19 | AZO | -6.58% | -9.29% | 51.19 | 14.99% |
| 20 | BARK | 59.79% | 23.97% | 50.00 | 2.22% |
| 21 | COST | 0.11% | -6.54% | 50.00 | 12.20% |
| 22 | HVT | 14.38% | -0.94% | 48.81 | 36.21% |
| 23 | KR | -8.45% | -9.22% | 48.81 | 0.76% |
| 24 | CASY | -3.26% | -8.15% | 47.62 | 31.25% |
| 25 | FIVE | 11.03% | -1.70% | 47.62 | 73.00% |
| 26 | FLXS | 43.40% | 18.78% | 47.62 | 11.08% |
| 27 | ORLY | -11.69% | -8.90% | 45.24 | 48.89% |
| 28 | BBY | -0.77% | -4.56% | 44.05 | 28.97% |
| 29 | LOW | 0.88% | -3.74% | 42.86 | 29.34% |
| 30 | BJ | -8.56% | -7.14% | 41.67 | -1.24% |
| 31 | AEO | 14.63% | 3.06% | 40.48 | 9.22% |
| 32 | KMX | 17.09% | 14.05% | 40.48 | -11.34% |
| 33 | CWH | 15.68% | 11.16% | 39.29 | 49.26% |
| 34 | WMT | -2.58% | -4.18% | 39.29 | 31.09% |
| 35 | DG | 1.23% | -1.77% | 38.10 | -30.25% |
| 36 | BBW | 12.25% | 7.20% | 36.90 | 45.77% |
| 37 | TGT | -0.32% | -3.12% | 36.90 | -2.84% |
| 38 | TJX | 9.80% | 0.79% | 36.90 | 52.87% |
| 39 | DLTR | 6.60% | -0.48% | 34.52 | -5.63% |
| 40 | AN | -2.77% | -2.85% | 32.14 | 45.03% |
| 41 | HD | 0.50% | -0.19% | 28.57 | 14.12% |
| 42 | SGU | -14.41% | 2.21% | 10.71 | 48.75% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source URLs, source locations, units, and treatment labels. The latest batch adds M, KR, DKS and GAP with five reported statement inputs each.
- The latest annual financial statements/results release used for this batch were available before July 1, 2022. Fiscal year ends differ by company. GAP's source is the company's FY2021 results release, which labels the statements unaudited.
- Kroger's net earnings including noncontrolling interests are used to align the consolidated income measure with the cash-flow statement.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 42-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
