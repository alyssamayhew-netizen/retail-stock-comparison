# Walmart — July 1, 2025 historical formula-input audit

This is a one-company reconstruction of point-in-time inputs and original app formulas. It does not produce peer percentiles, category scores, or a strategy rank.

## Point-in-time evidence

- Snapshot: July 1, 2025.
- Latest annual filing used: FY2025 Form 10-K filed March 14, 2025.
- Latest share-count cover-page disclosure before snapshot: 7,980,418,164 shares as of June 4, 2025, reported in the 10-Q filed June 6, 2025.
- Snapshot market price: split-adjusted Close $98.239998; dividend-adjusted Adj Close $97.192757. Raw Close is used for market capitalization; Adj Close is reserved for holding-period returns.
- Financial statement values below are USD millions unless otherwise stated.

## Corrected original-formula calculations

| Metric | Correct formula | Corrected result | Status |
|---|---|---:|---|
| NWC / Total Assets | (Current Assets - Current Liabilities) / Total Assets | -6.5661% | Verified |
| STA | (Net Income - Operating Cash Flow) / Total Assets | -6.2441% | Verified |
| CFOA | Sum of four most recent annual Free Cash Flow values / latest annual-balance-sheet Total Assets | 19.4918% | Reconstructed; denominator corrected to latest assets |
| SNOA | ((Total Assets - Cash) - (Total Assets - short-term debt - long-term debt - minority interest - preferred stock - common equity)) / Total Assets | 48.8649% | Recalculated from explicit filing components |
| BM | Common Stock Equity / Market Capitalization | 11.6089% | Recalculated; point-in-time shares and price |
| Earnings Yield | EBIT / EV; EV = market cap + total debt - (cash + current assets - current liabilities) + preferred stock + minority interest | 3.5040% | Recalculated using the exact original EV adjustment |
| ROC | EBIT / (Net PPE + Net Working Capital) | 28.5300% | Recalculated using the exact original denominator |
| MS | Mean of four annual (Yahoo Gross Profit / Yahoo Total Revenue) observations / sample standard deviation of those margins | 56.3597 | Reconstructed using the original Yahoo field mapping |
| MG | Geometric annual growth in Yahoo Gross Profit / Yahoo Total Revenue across four annual observations | -0.3300% | Reconstructed using the original Yahoo field mapping |

## Exact MS and MG definitions recovered

The original Retail_Stock_Comparison_App.ipynb notebook defines both metrics with years=4, using the four most recent common annual observations of Gross Profit and Total Revenue, ordered newest to oldest.

For each year:

Gross Margin = Yahoo Finance Gross Profit / Yahoo Finance Total Revenue

- **MS (Margin Stability):** arithmetic mean of the four gross margins divided by their sample standard deviation (pandas.Series.std(), default ddof=1). A zero or missing standard deviation returns unavailable.
- **MG (Margin Growth):** calculate each newer-year gross margin divided by the next older-year gross margin; multiply the three ratios, take the one-third power, then subtract one. This is the geometric annual growth rate across the three intervals. Non-positive ratios return unavailable.

## Yahoo field mapping matters

The notebook reads the Yahoo Finance rows named Gross Profit and Total Revenue. The current Yahoo Finance income-statement presentation shows Gross Profit = Total Revenue - Cost of Revenue for Walmart and the other pilot issuers. This is not always the same as an issuer's separately presented SEC "Gross profit" or "Gross margin" subtotal.

For Walmart FY2025:
- Yahoo Total Revenue = $680,985m.
- Yahoo Cost of Revenue = $511,753m.
- Yahoo Gross Profit = $680,985m - $511,753m = $169,232m.
- The issuer's 10-K separately reports Gross Profit of $162,785m, defined as Net Sales less Cost of Sales. That SEC subtotal is not the Yahoo Gross Profit field consumed by the original notebook.

### Walmart's four annual observations

| Fiscal year | Yahoo Total Revenue ($m) | Yahoo Cost of Revenue ($m) | Yahoo Gross Profit ($m) | Margin |
|---|---:|---:|---:|---:|
| 2025 | 680,985 | 511,753 | 169,232 | 24.8511% |
| 2024 | 648,125 | 490,142 | 157,983 | 24.3754% |
| 2023 | 611,289 | 463,721 | 147,568 | 24.1405% |
| 2022 | 572,754 | 429,000 | 143,754 | 25.0987% |

- Average gross margin = 24.6164%.
- Sample standard deviation = 0.4368 percentage points.
- MS = 0.2461641230 / 0.0043677314 = 56.3597.
- MG = -0.0033001841, or -0.3300% per year.

## Other point-in-time inputs

- Four annual FCF values (FY2025 to FY2022): $12,660m, $15,120m, $11,984m, and $11,075m; total $50,839m.
- The original `calculate_cfoa` function reads the annual Yahoo `balance_sheet` series and selects its first non-null Total Assets observation. Under the agreed annual-financial-statement-only pilot convention, the denominator is FY2025 Total Assets of $260,823m, not FY2022 assets. Walmart's FY2026 Q1 10-Q, filed June 6, 2025, also reported quarterly Total Assets of $262,372m; that newer quarterly figure is deliberately excluded to preserve annual-series parity with the original app and the pilot's annual-only input rule.
- CFOA = $50,839m / $260,823m = 19.4918%.
- Market capitalization = $98.239998 × 7,980,418,164 shares = $783,996.264m.
- Net working capital = $79,458m - $96,584m = -$17,126m.
- Net PPE = $119,993m.
- Total debt for the formula = short-term borrowings $3,068m + current maturities of long-term debt $2,598m + long-term debt $33,401m = $39,067m.
- Minority interest used in the original Yahoo-style equity field mapping = nonredeemable noncontrolling interest $6,408m. Redeemable noncontrolling interest is separately reported at $271m and is not included in total shareholders' equity; it is retained as a separate input rather than silently added to the mapped field.
- Preferred stock = $0m; the 10-K states no preferred shares were issued or outstanding.
- Common Stock Equity = $91,013m.

### Earnings Yield enterprise value

The formula's cash adjustment is not simply cash. It is cash + current assets - current liabilities:
- Cash + current assets - current liabilities = $9,037m + $79,458m - $96,584m = -$8,089m.
- EV = $783,996.264m + $39,067m - (-$8,089m) + $0m + $6,408m = $837,560.264m.
- EBIT proxy = operating income $29,348m.
- Earnings Yield = $29,348m / $837,560.264m = 3.5040%.

### Return on Capital

- Net PPE + NWC = $119,993m + (-$17,126m) = $102,867m.
- ROC = $29,348m / $102,867m = 28.5300%.

### SNOA

- Operating assets = total assets - cash = $260,823m - $9,037m = $251,786m.
- Operating liabilities = total assets - short-term debt - long-term debt - minority interest - preferred stock - common equity = $124,335m.
- SNOA = ($251,786m - $124,335m) / $260,823m = 48.8649%.

## Remaining limitations

- EBIT is represented by the filed operating income line; confirm exact live Yahoo field parity before broad expansion.
- The 10-K reports redeemable noncontrolling interest separately from total shareholders' equity. The $6,408m nonredeemable component is used for the current Yahoo-style minority-interest mapping; provider treatment of redeemable interest needs sensitivity review.
- MS/MG for all six pilot issuers are reconstructed from four point-in-time annual observations using Yahoo's Gross Profit / Total Revenue field mapping. These are source-reconstructed values, not archived yfinance downloads from July 2025.
- These are one-company formula values, not cross-sectional scores. No strategy or performance claim is made.

## Primary sources

- Original project code: `Pasted text(2).txt`, `calculate_cfoa` function; the code selects `asset_values.iloc[0]` after dropping nulls, i.e. the latest balance-sheet value.
- Original project notebook: Retail_Stock_Comparison_App.ipynb (user's Library copy; exact MS and MG definitions).
- FY2025 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm
- FY2024 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416924000056/wmt-20240131.htm
- FY2026 Q1 Form 10-Q (filed June 6, 2025): https://www.sec.gov/Archives/edgar/data/104169/000010416925000090/wmt-20250430.htm
- Historical market price source: Yahoo Finance via yfinance; committed pilot price file.
