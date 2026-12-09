# July 1, 2022 full-factor pilot — one-year forward comparison

## Scope and method

This is an exploratory six-stock comparison using WMT, TGT, HD, LOW, COST and AZO. Snapshot financials come from the latest eligible annual filings available before July 1, 2022, with point-in-time share counts and the July 1, 2022 closing price. Forward returns run from July 1, 2022 to July 3, 2023, the first trading session on or after the one-year anniversary.

Factor values are ranked only within these six companies using average percentile ranks. Higher-is-better factors receive higher percentiles; STA and SNOA are lower-is-better. The strategy weights match the app's current factor weights:

- Risk: NWC/TA 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%.
- Valuation: BM 50%, Earnings Yield 50%.
- Quality: ROC 40%, MS 30%, MG 30%.
- Overall: equal one-third weights to Risk, Valuation and Quality.
- Each strategy selects its top three companies and equal-weights them (one-third each).

## Company factor and score results

| Overall rank | Ticker | Risk | Valuation | Quality | Overall | Forward adjusted return |
|---:|---|---:|---:|---:|---:|---:|
| 1 | AZO | 58.33 | 91.67 | 43.33 | 64.44 | +14.9860% |
| 2 | COST | 41.67 | 75.00 | 70.00 | 62.22 | +12.2019% |
| 3 | HD | 60.83 | 58.33 | 61.67 | 60.28 | +14.1180% |
| 4 | WMT | 65.00 | 41.67 | 63.33 | 56.67 | +31.0854% |
| 5 | LOW | 51.67 | 58.33 | 55.00 | 55.00 | +29.3442% |
| 6 | TGT | 72.50 | 25.00 | 56.67 | 51.39 | -2.8352% |

## Strategy results

| Strategy | Selected companies | Equal-weight return | SPY return | Difference vs SPY |
|---|---|---:|---:|---:|
| Risk | TGT, WMT, HD | +14.1227% | +18.3079% | -4.1852 pp |
| Valuation | AZO, COST, LOW | +18.8440% | +18.3079% | +0.5362 pp |
| Quality | COST, WMT, HD | +19.1351% | +18.3079% | +0.8272 pp |
| Overall | AZO, COST, HD | +13.7686% | +18.3079% | -4.5393 pp |

## Important interpretation limits

- This is not a validated backtest of the full live app. The six-stock sample is a simplification and does not reproduce the full category-based peer universe.
- The six companies are drawn from the current app universe, so survivorship/current-universe bias applies.
- Several debt/lease field mappings remain provisional. Target, Home Depot and Lowe's use filing-based debt-only candidates where Yahoo-style capital-lease mapping has not been confirmed; Costco includes reported finance lease liabilities; AutoZone has no separate finance-lease liability field identified. This affects SNOA and Enterprise Value/Earnings Yield.
- Filing-reported operating income is used as the consistent EBIT proxy for EY, ROC and Altman Z; this is not certified historical Yahoo EBIT parity.
- Costco gross margin uses total revenue including membership fees less merchandise costs, which differs from Costco's reported gross margin on net sales.
- Yahoo Finance via yfinance is an unofficial source and historical prices may be revised. Adjusted Close is used for total returns, which already incorporates splits and dividends; dividends are not added again.
- No transaction costs, slippage or taxes are included.
- Six companies and one annual holding period are far too small to infer predictive power or statistical significance. These results are descriptive research, not investment advice.

## Price endpoints

| Ticker | Start Adj Close | End Adj Close | One-year total return |
|---|---:|---:|---:|
| WMT | $38.8428 | $50.9173 | +31.0854% |
| TGT | $122.4332 | $118.9620 | -2.8352% |
| HD | $248.3040 | $283.3596 | +14.1180% |
| LOW | $161.7362 | $209.1965 | +29.3442% |
| COST | $449.2338 | $504.0487 | +12.2019% |
| AZO | $2159.8101 | $2483.4800 | +14.9860% |
| SPY | $360.4896 | $426.4876 | +18.3079% |

The benchmark is SPY. The holding-period endpoint is July 3, 2023, because July 1, 2023 was not a trading session.
