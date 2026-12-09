# Walmart July 1, 2022 point-in-time input reconstruction

## Status

This is the first company-level record for the July 1, 2022 multi-snapshot pilot. The annual filing and the most recent pre-snapshot share-count filing have been identified. The financial-statement values below are transcribed from SEC filings. This is **not yet a validated full factor score or backtest result**: exact Yahoo field parity, the STA formula/input mapping, debt/lease mapping, and adjusted market-price series still need reconciliation.

## Filing availability

- Snapshot: July 1, 2022.
- Annual financial statements: Walmart FY2022 Form 10-K, filed March 18, 2022, for the fiscal year ended January 31, 2022.
- Four-year history: FY2021 Form 10-K filed March 19, 2021, supplies FY2021, FY2020 and FY2019 comparative statement data. Those data were public before the July 2022 snapshot.
- Share count: Walmart FY2023 Q1 Form 10-Q filed June 3, 2022, reports 2,741,150,050 shares outstanding as of June 1, 2022. This is the latest located share count before the snapshot.

Primary filings:
- [FY2022 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416922000012/wmt-20220131.htm)
- [FY2023 Q1 Form 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416922000029/wmt-20220430.htm)
- [FY2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416921000033/wmt-20210131.htm)

## Snapshot balance-sheet and income-statement inputs

All amounts are USD millions unless otherwise stated.

| Input | Value | Filing location / interpretation |
|---|---:|---|
| Current assets | 81,070 | FY2022 10-K consolidated balance sheet |
| Current liabilities | 87,379 | FY2022 10-K consolidated balance sheet |
| Total assets | 244,860 | FY2022 10-K consolidated balance sheet |
| Cash and cash equivalents | 14,760 | FY2022 10-K consolidated balance sheet |
| Short-term borrowings | 410 | FY2022 10-K consolidated balance sheet |
| Long-term debt due within one year | 2,803 | FY2022 10-K consolidated balance sheet |
| Long-term debt | 34,864 | FY2022 10-K consolidated balance sheet |
| Current finance lease obligations | 511 | Separately presented; debt mapping still under review |
| Long-term finance lease obligations | 4,243 | Separately presented; debt mapping still under review |
| Net property and equipment | 94,515 | FY2022 10-K consolidated balance sheet |
| Common shareholders' equity | 83,253 | Total Walmart shareholders' equity |
| Total equity including noncontrolling interest | 91,891 | FY2022 10-K consolidated balance sheet |
| Noncontrolling interest | 8,638 | FY2022 10-K consolidated balance sheet |
| Retained earnings | 86,904 | FY2022 10-K consolidated balance sheet |
| Total liabilities | 152,969 | Total assets less total equity; reconciles to balance sheet |
| Consolidated net income | 13,940 | FY2022 income statement |
| Net income attributable to Walmart | 13,673 | FY2022 income statement |
| Operating income | 25,942 | Filing-reported operating income; candidate EBIT proxy |
| Total revenue | 572,754 | FY2022 income statement |
| Cost of sales | 429,000 | Used as Yahoo Cost Of Revenue equivalent |

The FY2022 balance sheet also separately presents finance-lease obligations. The current pilot's SNOA/EY reconstruction convention has so far focused on borrowings and debt maturities; whether the Yahoo Finance debt fields include finance-lease obligations must be checked before treating those factor values as final. Operating lease obligations are not silently included.

## Four-year gross-margin and free-cash-flow history

The original app's MS/MG factors use Yahoo-style Gross Profit = Total Revenue − Cost Of Revenue. Walmart's filing presents Cost of Sales rather than a separate gross-profit subtotal, so the Yahoo-equivalent value is reconstructed as Total Revenue less Cost of Sales. It is intentionally not substituted with Walmart's segment gross-profit-rate disclosures. Gross Profitability is not one of the ten factors in the current retail scoring model; this calculation is retained only as an intermediate input check, not a model factor.

| Fiscal year | Revenue | Cost of sales | Yahoo-equivalent gross profit | Gross margin | Operating cash flow | Capex | Free cash flow |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2022 | 572,754 | 429,000 | 143,754 | 25.0987% | 24,181 | 13,106 | 11,075 |
| 2021 | 559,151 | 420,315 | 138,836 | 24.8298% | 36,074 | 10,264 | 25,810 |
| 2020 | 523,964 | 394,605 | 129,359 | 24.6885% | 25,255 | 10,705 | 14,550 |
| 2019 | 514,405 | 385,301 | 129,104 | 25.0977% | 27,753 | 10,344 | 17,409 |

Four-year FCF sum = **$68,844 million**. Latest annual total assets at the snapshot = **$244,860 million**. Reconstructed CFOA = 68,844 / 244,860 = **28.1157%**.

Using the four gross margins above:
- MS (mean gross margin / sample standard deviation) = **122.1494**.
- MG (geometric annual growth across the three adjacent gross-margin ratios) = **+0.0013% per year**, effectively flat.

These are filing-based reconstructions of Yahoo-equivalent fields, not archived Yahoo Finance responses from July 2022.

## Preliminary formula checks

The following are arithmetic checks on the sourced inputs, not peer percentiles or strategy ranks:

| Metric | Preliminary value | Status |
|---|---:|---|
| NWC / Total Assets | −2.5766% | Directly reconstructed from current assets, current liabilities and total assets |
| CFOA | 28.1157% | Four annual FCF values / latest annual total assets |
| MS | 122.1494 | Four Yahoo-equivalent gross margins; sample standard deviation |
| MG | +0.0013% | Geometric annual gross-margin growth |
| Book-to-Market | 26.0655% | Provisional: common equity / market cap |
| ROC | 29.4107% | Provisional: operating income / (net PPE + NWC) |
| Earnings Yield | 7.2532% | Provisional: operating income / EV; excludes finance-lease debt pending field mapping |
| Altman Z | 2.3575 | Provisional: operating income as EBIT candidate and provisional historical market cap |
| SNOA | 47.0506% | Provisional: excludes separately presented finance-lease obligations pending field mapping |
| STA | Not calculated | Exact current-app formula and point-in-time input mapping still need to be confirmed |

## Market-cap and corporate-action handling

The 10-Q reports **2,741,150,050 pre-split shares** as of June 1, 2022. Walmart later effected a 3-for-1 split in February 2024. The historical price source reports the July 1, 2022 close as **$38.84 on a post-split-adjusted basis**. To keep units consistent, the share count is multiplied by three to 8,223,450,150 post-split-equivalent shares. This implies market capitalization of approximately **$319.399 billion**. The split adjustment changes share units, not total market value.

Sources:
- [Walmart stock split history](https://stock.walmart.com/stock-data/stock-split-history)
- [Walmart announcement of 3-for-1 split](https://corporate.walmart.com/news/2024/01/30/walmart-announces-3-for-1-stock-split)
- [StatMuse daily WMT price history showing July 1, 2022 close](https://www.statmuse.com/money/ask/wmt-stock-price-july-2022)

The close is currently treated as a provisional split-adjusted historical close for market capitalization. It is not used as a dividend-adjusted return series. The July 1, 2022 to July 3, 2023 adjusted-close series for WMT and SPY must be captured and reconciled before the holding-period return is accepted.

## Open validation items

1. Confirm the exact current-app STA definition and its required lagged balance-sheet inputs.
2. Reconcile Yahoo's Current Debt And Capital Lease Obligation and Long Term Debt And Capital Lease Obligation fields to Walmart's separately reported borrowings and finance-lease obligations.
3. Confirm whether the point-in-time EBIT field can be represented by filing-reported operating income for this historical snapshot. Label it as a proxy unless exact historical Yahoo parity is available.
4. Obtain a consistent dividend- and split-adjusted WMT and SPY price series for July 1, 2022 through July 3, 2023.
5. Once the price and debt mapping are resolved, recompute BM, EY, ROC, Altman Z and SNOA, then apply cross-sectional percentiles only after all six companies' inputs are available.

No strategy score, stock selection, or return claim is made from this single-company record.
