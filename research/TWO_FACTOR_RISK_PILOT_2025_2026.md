# Two-factor Risk pilot: July 1, 2025 to July 1, 2026

**Status:** exploratory proof-of-concept, not a validated full-strategy backtest.

## Method
- Universe: WMT, TGT, HD, LOW, COST, AZO (six current-app US companies).
- Snapshot: July 1, 2025; the financial inputs were filed before that date.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile among these six stocks; the two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked stocks, held for approximately 12 months.
- Returns: Yahoo adjusted-close endpoint ratios, including dividend and split adjustments; no dividends are added a second time.
- Benchmark: SPY adjusted-close return over the same dates.

## Result
- Top three: LOW, WMT, COST
- Equal-weight top-three return: **1.6591%**
- SPY return: **22.0794%**
- Difference versus SPY: **-20.4203 percentage points**

## Ranked observations
| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
| 1 | LOW | 3.71% | -6.19% | 91.67 | -1.03% |
| 2 | WMT | -6.57% | -6.24% | 66.67 | 11.70% |
| 3 | COST | -1.74% | -5.69% | 66.67 | -5.69% |
| 4 | HD | 3.14% | -5.21% | 58.33 | -3.48% |
| 5 | TGT | -2.33% | -5.67% | 50.00 | 30.95% |
| 6 | AZO | -8.19% | -1.99% | 16.67 | -13.46% |

## Important limitations
- This tests only two formulas, not the complete Risk strategy or any Valuation, Quality, or Overall strategy.
- The six-company sample is selected from today's app universe and is survivorship/current-universe biased.
- Six observations are far too few to establish predictive power or statistical significance.
- The equal-weight top-three rule is a simple demonstration choice, not an optimized or recommended portfolio.
- Yahoo is an unofficial price source and may revise historical adjusted prices.
- No transaction costs, taxes, slippage, or intraperiod portfolio risk are modeled.
- This is not investment advice and must not be presented as evidence of repeatable outperformance.
