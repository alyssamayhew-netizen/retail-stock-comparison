# July 2023 full-factor pilot comparison

**Snapshot:** July 1, 2023; market-cap price date July 3, 2023.
**Forward period:** July 3, 2023 through July 1, 2024.
**Universe:** WMT, TGT, HD, LOW, COST and AZO. **Benchmark:** SPY.

## Overall scores and returns

| Rank | Ticker | Risk | Valuation | Quality | Overall | Adjusted return |
|---:|---|---:|---:|---:|---:|---:|
| 1 | TGT | 75.00 | 41.67 | 100.00 | 72.22 | 11.7023% |
| 2 | COST | 49.17 | 75.00 | 76.67 | 66.94 | 60.9487% |
| 3 | WMT | 57.50 | 58.33 | 63.33 | 59.72 | 29.7831% |
| 4 | AZO | 65.00 | 66.67 | 36.67 | 56.11 | 14.0653% |
| 5 | LOW | 44.17 | 66.67 | 45.00 | 51.94 | -2.9560% |
| 6 | HD | 59.17 | 41.67 | 28.33 | 43.06 | 11.2921% |

## Strategy comparison

| Strategy | Top three | Equal-weight return | Difference vs SPY |
|---|---|---:|---:|
| Risk | TGT, AZO, HD | +12.3533% | -12.2480 pp |
| Valuation | COST, AZO, LOW | +24.0193% | -0.5819 pp |
| Quality | TGT, COST, WMT | +34.1447% | +9.5435 pp |
| Overall | TGT, COST, WMT | +34.1447% | +9.5435 pp |

SPY adjusted total return: **24.6013%**.

## Calculation conventions

Factor percentiles are ranked only across these six companies, using average ranks for ties. Higher is better except STA and SNOA, which are lower-is-better.
Risk weights: NWC/TA 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%. Valuation weights: BM 50%, EY 50%. Quality weights: ROC 40%, MS 30%, MG 30%. Overall is the equal-weight average of Risk, Valuation and Quality.
CFOA is the sum of four annual free-cash-flow observations divided by snapshot total assets. MS is mean gross margin divided by its sample standard deviation. MG is the annualized geometric change from the oldest to newest of four gross-margin observations.
Debt for SNOA and enterprise value excludes finance lease obligations, matching the 2025 pilot debt mapping. Walmart ordinary debt is $39,212 million; its separately disclosed finance lease obligations are excluded. Operating lease liabilities are excluded.
EBIT uses filing-reported operating income (or AutoZone's reported operating profit) as a consistent proxy. This is not certified parity with Yahoo Finance's historical EBIT field.
Forward returns use Yahoo Finance adjusted-close endpoint ratios. Adjusted Close incorporates splits and dividends; no separate dividend amount is added.

## Interpretation and limitations

The Quality and Overall top-three portfolios (TGT, COST, WMT) returned **34.1447%**, compared with SPY's 24.6013%. This is one historical observation, not evidence of predictive ability.
This is a deliberately small six-stock demonstration, not a robust backtest. The sample is drawn from the current app universe, creating survivorship/current-universe bias. Factor ranks are relative only to these six names, not the full retail peer universe. Inputs include provisional debt/lease mappings, an EBIT proxy, and a Costco gross-margin convention that includes membership-fee revenue. Results exclude transaction costs, slippage and taxes. Yahoo historical data is unofficial and may be revised. Top-three equal weighting is a demonstration rule, not an optimized strategy or investment recommendation.

Reproduce the calculations with the full_factor_pilot_2023.py script using the checked-in snapshot, annual-history and price-endpoint CSVs.
