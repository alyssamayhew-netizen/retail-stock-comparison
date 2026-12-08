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
| CFOA | Sum of four most recent annual Free Cash Flow values / latest annual Total Assets available at snapshot | 20.7625% | Reconstructed; annual FCF source definition matches OCF less capex |
| SNOA | ((Total Assets - Cash) - (Total Assets - short-term debt - long-term debt - minority interest - preferred stock - common equity)) / Total Assets | 48.8649% | Recalculated from explicit filing components |
| BM | Common Stock Equity / Market Capitalization | 11.6089% | Recalculated; point-in-time shares and price |
| Earnings Yield | EBIT / EV; EV = market cap + total debt - (cash + current assets - current liabilities) + preferred stock + minority interest | 3.5040% | Recalculated using the exact original EV adjustment |
| ROC | EBIT / (Net PPE + Net Working Capital) | 28.5300% | Recalculated using the exact original denominator |
| MS | Mean of four annual (Gross Profit / Total Revenue) observations / sample standard deviation of those margins | 55.7756 | Exact original notebook implementation; denominator corrected to Total Revenue |
| MG | Geometric annual growth in Gross Profit / Total Revenue across four annual observations (three year-to-year intervals) | -0.4461% | Exact original notebook implementation; denominator corrected to Total Revenue |

## Exact MS and MG definitions recovered

The original Retail_Stock_Comparison_App.ipynb notebook defines both metrics with years=4, using the four most recent common annual observations of Gross Profit and Total Revenue, ordered newest to oldest.

For each year:

Gross Margin = Gross Profit / Total Revenue

- **MS (Margin Stability):** arithmetic mean of the four gross margins divided by their sample standard deviation (pandas.Series.std(), default ddof=1). A zero or missing standard deviation returns unavailable.
- **MG (Margin Growth):** calculate each newer-year gross margin divided by the next older-year gross margin; multiply the three ratios, take the one-third power, then subtract one. This is the geometric annual growth rate across the three intervals. Non-positive ratios return unavailable.

**Important correction:** the original function uses the Yahoo Finance row Total Revenue, not Net Sales. Walmart reports total revenues that include membership and other income, while gross profit is defined as net sales less cost of sales. The first provisional calculation used Net Sales as the denominator and therefore did not exactly reproduce the notebook. It has been corrected below. This is precisely why we are reconciling field names before scaling the backtest.

These are not the eight-year versions sometimes described in external investment literature. The notebook's actual implementation is four annual observations. The app's input is Gross Profit / Total Revenue, not Gross Profit / Total Assets.

### Walmart's four annual observations

| Fiscal year | Gross profit ($m) | Total revenue ($m) | Gross margin |
|---|---:|---:|---:|
| 2025 | 162,785 | 680,985 | 23.9043% |
| 2024 | 152,495 | 648,125 | 23.5286% |
| 2023 | 142,160 | 611,289 | 23.2558% |
| 2022 | 138,762 | 572,754 | 24.2272% |

- Average gross margin = 23.7290%.
- Sample standard deviation = 0.4254 percentage points.
- MS = 0.2372897894 / 0.0042543673 = 55.7756.
- The three newer/older margin ratios compound to MG = -0.0044613179, or -0.4461% per year.

## Source inputs and reconciliation

### Annual and point-in-time market inputs

- Four annual FCF values (FY2025 to FY2022): $12,660m, $15,120m, $11,984m, and $11,075m; total $50,839m.
- FY2022 total assets: $244,860m. CFOA = 50,839 / 244,860 = 20.7625%.
- Four-year total revenue values are $680,985m, $648,125m, $611,289m and $572,754m. The first three are in the FY2025 10-K; FY2022 is confirmed in the FY2024 10-K.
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
- This replaces the earlier incorrect candidate denominator of debt + equity - cash.

### SNOA

- Operating assets = total assets - cash = $260,823m - $9,037m = $251,786m.
- Operating liabilities = total assets - short-term debt - long-term debt - minority interest - preferred stock - common equity = $124,335m.
- SNOA = ($251,786m - $124,335m) / $260,823m = 48.8649%.
- Debt includes short-term borrowings, current maturities of long-term debt, and long-term debt. Minority interest and preferred stock are separately identified above.

## Remaining limitations

- EBIT is represented by the filed operating income line, consistent with the available annual statement input; this mapping should be confirmed against the original live Yahoo field if exact provider parity is required.
- The 10-K reports redeemable noncontrolling interest separately from total shareholders' equity. The Yahoo field mapping used here is the nonredeemable $6,408m component; sensitivity to provider treatment of redeemable interest should be checked before broad expansion.
- MS and MG now match the original four-year notebook formula and Yahoo field names. Historical values still need to be reconstructed for the other five companies using point-in-time filings, with Total Revenue kept distinct from Net Sales wherever the issuer reports membership or other revenue separately.
- These are one-company formula values, not cross-sectional scores. No strategy or performance claim is made.

## Primary sources

- Original project notebook: Retail_Stock_Comparison_App.ipynb (user's Library copy; exact function definitions in the MS and MG calculation cells).
- FY2025 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm
- FY2024 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416924000056/wmt-20240131.htm
- FY2026 Q1 Form 10-Q (filed June 6, 2025): https://www.sec.gov/Archives/edgar/data/104169/000010416925000090/wmt-20250430.htm
- Historical market price source: Yahoo Finance via yfinance; committed pilot price file.
