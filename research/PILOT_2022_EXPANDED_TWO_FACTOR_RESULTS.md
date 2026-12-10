# Expanded two-factor Risk pilot — July 1, 2022

**Status:** exploratory expansion of the two-factor research variant; not the complete Store Risk strategy.

## Scope and method

- Universe: 14 current-app US companies — the original six-company pilot plus eight additional retailers: BURL, BARK, BBW, CATO, CPNG, GIFT, GROV and PTON.
- Snapshot: July 1, 2022. The eight additional companies use reported financial-statement figures from filings available by the snapshot. The original six use the existing point-in-time research reconstruction.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile across these 14 companies. The two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked companies, held from the July 1, 2022 price endpoint to the first available trading session on/after July 1, 2023.
- Returns: Yahoo adjusted-close endpoint ratios from the existing broad return panel; benchmark is SPY over the same period.

## Result

- Top three by two-factor score: **CPNG, GROV, GIFT**
- Equal-weight top-three return: **52.30%**
- Median return among the three selected companies: **15.29%**
- SPY return: **18.31%**
- Difference versus SPY: **+33.99 percentage points**

The arithmetic average is heavily affected by GIFT's **233.33%** return, while GROV returned **-91.72%**. The median selected-stock return is therefore a useful companion statistic.

## Ranked observations

| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | CPNG | 10.33% | -13.10% | 78.57 | 15.29% |
| 2 | GROV | 39.30% | -4.83% | 78.57 | -91.72% |
| 3 | GIFT | 8.94% | -148.72% | 78.57 | 233.33% |
| 4 | BURL | 8.46% | -5.99% | 60.71 | 15.23% |
| 5 | CATO | 17.60% | -3.62% | 60.71 | -22.85% |
| 6 | BARK | 59.79% | 23.97% | 53.57 | 2.22% |
| 7 | COST | 0.11% | -6.54% | 53.57 | 12.20% |
| 8 | PTON | 35.11% | 1.13% | 53.57 | -10.30% |
| 9 | LOW | 0.88% | -3.74% | 46.43 | 29.34% |
| 10 | AZO | -6.58% | -9.29% | 46.43 | 14.99% |
| 11 | BBW | 12.25% | 7.20% | 42.86 | 45.77% |
| 12 | WMT | -2.58% | -4.18% | 35.71 | 31.09% |
| 13 | HD | 0.50% | -0.19% | 32.14 | 14.12% |
| 14 | TGT | -0.32% | -3.12% | 28.57 | -2.84% |

## Data and limitations

- The eight additional companies' input figures are recorded in `GIFT_GROV_MANUAL_FACTS.csv`, with source filing URLs, line references, units, and treatment labels. BURL, CATO and BBW were newly supplemented with the five inputs required for these two factors.
- This is a reduced two-factor variant only. It does not calculate the full Risk, Valuation, Quality or Overall scores.
- The 14-company group is a selected subset of today's universe, not a complete point-in-time retail universe. Survivorship and selection bias remain.
- Small companies such as GIFT and GROV can have extreme price movements; the result is sensitive to individual observations and is not evidence of repeatable performance.
- Yahoo adjusted prices are unofficial and revisable. No transaction costs, taxes, slippage or cash drag are included.
- This is a school-project research illustration, not an investment recommendation.
