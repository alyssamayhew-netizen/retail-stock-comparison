# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 46 current-app US companies — the original six-company pilot plus 40 additional retailers.
- Snapshot: July 1, 2022. Newly added companies use reported financial-statement figures from company filings or results releases available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 46 companies, with higher NWC/TA and lower STA receiving higher percentiles. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **FIGS, RENT, GROV**
- Equal-weight top-three return: **-46.77%**
- Median return among the three selected companies: **-34.41%**
- SPY return: **+18.31%**
- Difference versus SPY: **-65.08 percentage points**

The arithmetic average should be read alongside the median because a small number of extreme company returns can dominate a concentrated three-stock portfolio.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | FIGS | 74.08% | -24.38% | 97.83 | -14.18% |
| 2 | RENT | 43.78% | -37.88% | 95.65 | -34.41% |
| 3 | GROV | 39.30% | -4.83% | 78.26 | -91.72% |
| 4 | AOUT | 42.05% | -4.37% | 77.17 | -6.81% |
| 5 | CPNG | 10.33% | -13.10% | 72.83 | +15.29% |
| 6 | GIFT | 8.94% | -148.72% | 72.83 | +233.33% |
| 7 | KSS | 11.54% | -8.85% | 70.65 | -7.37% |
| 8 | CATO | 17.60% | -3.62% | 64.13 | -22.85% |
| 9 | DKS | 26.48% | -1.07% | 60.87 | +75.54% |
| 10 | M | 7.63% | -7.29% | 58.70 | -4.96% |
| 11 | MUSA | 2.28% | -8.41% | 58.70 | +31.76% |
| 12 | BURL | 8.46% | -5.99% | 56.52 | +15.23% |
| 13 | TSCO | 15.26% | -1.82% | 55.43 | +14.64% |
| 14 | PTON | 35.11% | 1.13% | 54.35 | -10.30% |
| 15 | ROST | 23.89% | -0.12% | 54.35 | +57.66% |
| 16 | RVLV | 58.20% | 7.81% | 54.35 | -36.53% |
| 17 | GAP | 8.53% | -4.33% | 53.26 | +13.49% |
| 18 | AAP | 8.98% | -4.07% | 52.17 | -57.82% |
| 19 | ANF | 16.76% | -0.26% | 51.09 | +117.05% |
| 20 | AZO | -6.58% | -9.29% | 51.09 | +14.99% |
| 21 | BARK | 59.79% | 23.97% | 50.00 | +2.22% |
| 22 | HVT | 14.38% | -0.94% | 48.91 | +36.21% |
| 23 | COST | 0.11% | -6.54% | 48.91 | +12.20% |
| 24 | KR | -8.45% | -9.22% | 48.91 | +0.76% |
| 25 | FIVE | 11.03% | -1.70% | 47.83 | +73.00% |
| 26 | FLXS | 43.40% | 18.78% | 47.83 | +11.08% |
| 27 | OLLI | 23.51% | 5.70% | 47.83 | -1.57% |
| 28 | CASY | -3.26% | -8.15% | 46.74 | +31.25% |
| 29 | SFM | 1.86% | -4.13% | 45.65 | +42.65% |
| 30 | ORLY | -11.69% | -8.90% | 45.65 | +48.89% |
| 31 | BBY | -0.77% | -4.56% | 43.48 | +28.97% |
| 32 | BOOT | 17.12% | 8.63% | 42.39 | +24.44% |
| 33 | AEO | 14.63% | 3.06% | 41.30 | +9.22% |
| 34 | BJ | -8.56% | -7.14% | 41.30 | -1.24% |
| 35 | LOW | 0.88% | -3.74% | 41.30 | +29.34% |
| 36 | WMT | -2.58% | -4.18% | 39.13 | +31.09% |
| 37 | KMX | 17.09% | 14.05% | 39.13 | -11.34% |
| 38 | CWH | 15.68% | 11.16% | 38.04 | +49.26% |
| 39 | TJX | 9.80% | 0.79% | 38.04 | +52.87% |
| 40 | BBW | 12.25% | 7.20% | 36.96 | +45.77% |
| 41 | DG | 1.23% | -1.77% | 36.96 | -30.25% |
| 42 | TGT | -0.32% | -3.12% | 35.87 | -2.84% |
| 43 | DLTR | 6.60% | -0.48% | 35.87 | -5.63% |
| 44 | AN | -2.77% | -2.85% | 31.52 | +45.03% |
| 45 | HD | 0.50% | -0.19% | 28.26 | +14.12% |
| 46 | SGU | -14.41% | 2.21% | 11.96 | +48.75% |

## Data and limitations

- Historical financial inputs are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source URLs, source locations, units, and treatment labels. The latest batches add M, KR, DKS, GAP, MUSA, BOOT, OLLI and SFM with five reported statement inputs each. The latest four additions use Murphy USA FY2021 (unaudited release), Boot Barn FY2022, Ollie's FY2022 and Sprouts FY2021 statements; all source materials were available before the snapshot.
- The latest annual financial statements/results release used for this batch were available before July 1, 2022. Fiscal year ends differ by company. GAP's source is the company's FY2021 results release, which labels the statements unaudited.
- Kroger's net earnings including noncontrolling interests are used to align the consolidated income measure with the cash-flow statement.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 46-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- The portfolio is concentrated in only three names and can be highly sensitive to individual observations.
- STA as defined can give unusual results when a company has negative earnings or operating cash flow; it should be reviewed before using it as a risk measure.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
