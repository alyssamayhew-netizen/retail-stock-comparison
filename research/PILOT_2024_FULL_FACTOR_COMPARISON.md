# July 2024 full-factor pilot comparison

**Snapshot date:** July 1, 2024 (market session).
**Forward period:** July 1, 2024 through July 1, 2025.
**Universe:** WMT, TGT, HD, LOW, COST and AZO. **Benchmark:** SPY.

## Overall scores and one-year adjusted returns

| Rank | Ticker | Risk | Valuation | Quality | Overall | Adjusted return |
|---:|---|---:|---:|---:|---:|---:|
| 1 | COST | 42.50 | 75.00 | 88.33 | 68.61 | +17.1920% |
| 2 | TGT | 66.67 | 25.00 | 95.00 | 62.22 | -26.2155% |
| 3 | WMT | 65.00 | 58.33 | 61.67 | 61.67 | +47.0789% |
| 4 | AZO | 72.50 | 66.67 | 41.67 | 60.28 | +31.2695% |
| 5 | HD | 49.17 | 66.67 | 33.33 | 49.72 | +13.6735% |
| 6 | LOW | 54.17 | 58.33 | 30.00 | 47.50 | +9.0815% |

## Strategy comparison

| Strategy | Top three | Equal-weight return | Difference vs SPY |
|---|---|---:|---:|
| Risk | AZO, TGT, WMT | +17.3776% | +2.7073 pp |
| Valuation | COST, AZO, HD | +20.7117% | +6.0414 pp |
| Quality | TGT, COST, WMT | +12.6851% | -1.9852 pp |
| Overall | COST, TGT, WMT | +12.6851% | -1.9852 pp |

SPY adjusted total return: **14.6703%**.

## Calculation conventions

Factor percentiles are ranked only across these six companies, using average ranks for ties. Higher is better except STA and SNOA. Risk weights: NWC/TA 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%. Valuation weights: BM 50%, EY 50%. Quality weights: ROC 40%, MS 30%, MG 30%. Overall is the equal-weight average of Risk, Valuation and Quality.
CFOA is the sum of four annual free-cash-flow observations divided by snapshot total assets. MS is mean gross margin divided by sample standard deviation. MG is the annualized geometric change from the oldest to newest of four gross-margin observations.
Ordinary borrowings and debt are used for SNOA and enterprise value; finance lease obligations are excluded from those calculations, and operating lease liabilities are excluded. EBIT uses filing-reported operating income (AutoZone's reported operating profit) as a proxy, not certified parity with Yahoo Finance's historical EBIT field.
Forward returns use Yahoo Finance adjusted-close endpoint ratios. Adjusted Close incorporates splits and dividends; no separate dividends are added. July 1, 2024 and July 1, 2025 are both trading sessions.

## Interpretation and limitations

The Overall strategy selected COST, TGT and WMT. Its equal-weighted adjusted return was **12.6851%**, compared with SPY's **14.6703%** (underperformance of 1.9852 percentage points). The strongest individual stock return was WMT at +47.0789%; TGT was the weakest at -26.2155%.
This is a small six-stock exploratory demonstration, not a validated or predictive backtest. The sample is drawn from the current app universe, creating survivorship/current-universe bias. Percentile ranks are relative only to these six names, not the full retail peer universe. Debt/lease mappings remain provisional; EBIT is a proxy; Costco's gross-margin convention includes membership-fee revenue. No transaction costs, slippage or taxes are included. Yahoo historical data is unofficial and may be revised. The top-three equal-weight rule is a demonstration choice, not an optimized strategy or investment recommendation.
Debt/lease treatment should be reconciled across all snapshot years before interpreting cross-year performance as a clean apples-to-apples model test.

Reproduce the calculations with `full_factor_pilot_2024.py` using the checked-in snapshot, annual-history and price-endpoint CSVs.
