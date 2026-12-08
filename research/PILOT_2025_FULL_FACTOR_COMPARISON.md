# Provisional full-factor comparison — July 1, 2025 to July 1, 2026

## Strategy construction

This is an exploratory six-stock research comparison, not a validated backtest of the full live app. Each formula is converted to a cross-sectional percentile rank across these six pilot companies. Higher-is-better factors receive higher percentiles; STA and SNOA are ranked lower-is-better. Ties receive average ranks.

- Risk = NWC/TA 10% + STA 15% + SNOA 15% + CFOA 25% + Altman Z 35%.
- Valuation = BM 50% + Earnings Yield 50%.
- Quality = ROC 40% + MS 30% + MG 30%.
- Overall = equal one-third weights to Risk, Valuation and Quality.
- The top three Overall names are equally weighted for the one-year comparison.

This six-stock peer set is a pilot simplification. It does not reproduce the app's full category-based peer universe, and it is not a broad retail-sector percentile population.

## Rankings and forward returns

| Overall rank | Ticker | Risk | Valuation | Quality | Overall | One-year adjusted return |
|---:|---|---:|---:|---:|---:|---:|
| 1 | LOW | 78.33 | 50.00 | 81.67 | 70.00 | -1.0300% |
| 2 | HD | 48.33 | 50.00 | 83.33 | 60.56 | -3.4816% |
| 3 | AZO | 41.67 | 50.00 | 85.00 | 58.89 | -13.4578% |
| 4 | WMT | 60.83 | 58.33 | 43.33 | 54.17 | +11.6957% |
| 5 | TGT | 44.17 | 100.00 | 16.67 | 53.61 | +30.9507% |
| 6 | COST | 76.67 | 41.67 | 40.00 | 52.78 | -5.6884% |

## Portfolio comparison

- Selected top three: LOW, HD, AZO.
- Equal-weight portfolio return: **-5.9898%**.
- SPY adjusted return: **+22.0794%**.
- Difference versus SPY: **-28.0692 percentage points**.

## Category-only comparison

| Strategy | Top three | Equal-weight return | Difference vs SPY |
|---|---|---:|---:|
| Risk | LOW, COST, WMT | +1.6591% | -20.4203 pp |
| Valuation | TGT, WMT, HD | +13.0549% | -9.0245 pp |
| Quality | AZO, HD, LOW | -5.9898% | -28.0692 pp |
| Overall | LOW, HD, AZO | -5.9898% | -28.0692 pp |

Returns use Yahoo Finance adjusted-close endpoint ratios, which incorporate splits and dividends; dividends are not added again. The pilot excludes transaction costs, slippage and taxes.

## Interpretation and limitations

- This is the first full-formula comparison output, but the inputs are not all provider-parity validated. EY, ROC and Altman Z use filing-derived EBIT mappings; SNOA, CFOA, MS and MG are filing-based reconstructions; BM uses the latest pre-snapshot share-count disclosures and snapshot close.
- The fixed six-company sample is drawn from the current app universe, so survivorship/current-universe bias applies.
- Six observations are far too few to infer predictive power, statistical significance or a robust strategy.
- Percentile ranks are relative only to these six names. The results can change materially with a broader retail peer universe.
- Top-three equal weighting is a demonstration rule, not an optimized or recommended allocation.
- TGT had the strongest realized return (+30.9507%) but ranked fifth under the provisional Overall score. The top-three basket did not outperform SPY in this window.
- This result must not be presented as proof of investment performance or as a recommendation.

The calculation is reproducible from the checked-in source CSVs with the full_factor_pilot.py script.
