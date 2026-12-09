# Walmart July 1, 2022 point-in-time input reconstruction

## Status

This is the first company-level record for the July 1, 2022 multi-snapshot pilot. The annual filing and the most recent pre-snapshot share-count filing have been identified. The financial-statement values below are transcribed from SEC filings. This is **not yet a validated full factor score or backtest result**: the historical Yahoo field response is unavailable, so EBIT and some field mappings remain filing-based proxies; dividend-adjusted daily return endpoints still need a consistent series.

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
| Current debt due within one year | 2,803 | FY2022 10-K consolidated balance sheet |
| Current finance lease obligations | 511 | FY2022 10-K consolidated balance sheet |
| Long-term finance lease obligations | 4,243 | FY2022 10-K consolidated balance sheet |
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

The original app's SNOA function explicitly requests Yahoo fields named `Current Debt And Capital Lease Obligation` and `Long Term Debt And Capital Lease Obligation`. The filing-based mapping therefore includes borrowings, current maturities of long-term debt, and finance-lease obligations: current = 410 + 2,803 + 511 = **3,724**; long-term = 34,864 + 4,243 = **39,107**; combined debt-and-capital-lease candidate = **42,831 million**. Operating lease obligations (1,483 current and 13,009 long-term) are excluded because the requested Yahoo fields specify capital leases, not operating leases. The EY function separately requests Yahoo `Total Debt`; for this reconstruction it is provisionally mapped to the same 42,831 million sum. The historical Yahoo response is unavailable, so this is a transparent filing-based mapping, not certified provider parity.

## Four-year gross-margin and free-cash-flow history

The original app's MS/MG factors use Yahoo-style Gross Profit = Total Revenue − Cost Of Revenue. Walmart's filing presents Cost of Sales rather than a separate gross-profit subtotal, so the Yahoo-equivalent value is reconstructed as Total Revenue less Cost of Sales. It is intentionally not substituted with Walmart's segment gross-profit-rate disclosures. Gross Profitability is not one of the ten factors in the current retail scoring model; this calculation is retained only as an intermediate input check, not a model factor.

| Fiscal year | Revenue | Cost of sales | Yahoo-equivalent gross profit | Gross margin | Operating cash flow | Capex | Free cash flow |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2022 | 572,754 | 429,000 | 143,754 | 25.0987% | 24,181 | 13,106 | 11,075 |
| 2021 | 559,151 | 420,315 | 138,836 | 24.8298% | 36,074 | 10,264 | 25,810 |
| 2020 | 523,964 | 394,605 | 129,359 | 24.6885% | 25,255 | 10,705 | 14,550 |
| 2019 | 514,405 | 385,301 | 129,104 | 25.0977% | 27,753 | 10,344 | 17,409 |

Four-year FCF sum = **$68,844 million**. Latest annual total assets at the snapshot = **$244,860 million**. Reconstructed CFOA = 68,844 / 244,860 = **28.1157%**.

## STA (scaled total accruals)

The six-company 2025 verified-input file stores STA values that exactly reproduce as `(consolidated net income − operating cash flow) / total assets`. This matches the standard scaled-total-accruals definition. For Walmart FY2022: (13,940 − 24,181) / 244,860 = **−4.1824%**. Lower is treated as better in the pilot. This is distinct from NWC/TA and SNOA.

Using the four gross margins above:
- MS (mean gross margin / sample standard deviation) = **122.1494**.
- MG (geometric annual growth across the three adjacent gross-margin ratios) = **+0.0013% per year**, effectively flat.

These are filing-based reconstructions of Yahoo-equivalent fields, not archived Yahoo Finance responses from July 2022.

## Preliminary formula checks

The following are arithmetic checks on the sourced inputs, not peer percentiles or strategy ranks:

| Metric | Preliminary value | Status |
|---|---:|---|
| NWC / Total Assets | −2.5766% | Directly reconstructed from current assets, current liabilities and total assets |
| STA | −4.1824% | (Consolidated net income − operating cash flow) / total assets; matches the 2025 pilot input values |
| CFOA | 28.1157% | Four annual FCF values / latest annual total assets |
| MS | 122.1494 | Four Yahoo-equivalent gross margins; sample standard deviation |
| MG | +0.0013% | Geometric annual gross-margin growth |
| Book-to-Market | 24.7668% | Provisional: common equity / split-adjusted close-based market cap |
| ROC | 29.4107% | Provisional: operating income / (net PPE + NWC) |
| Earnings Yield | 6.8419% | Provisional: operating income / EV; EV uses debt-and-capital-lease candidate of 42,831m |
| Altman Z | 2.3581 | Provisional: operating income as EBIT candidate and split-adjusted close-based market cap |
| SNOA | 48.9921% | Provisional: includes finance-lease obligations in Yahoo-style capital-lease debt fields; operating leases excluded |
| STA | Not calculated | Exact current-app formula and point-in-time input mapping still need to be confirmed |

## Market-cap and corporate-action handling

The 10-Q reports **2,741,150,050 pre-split shares** as of June 1, 2022. Yahoo's historical `Close` for July 1, 2022 is **$40.876667**, adjusted for Walmart's later 3-for-1 split but not for dividends. To match units, multiply the reported share count by three to **8,223,450,150** and use Yahoo `Close` (not `Adj Close`): 8,223,450,150 × $40.876667 = approximately **$336.147 billion**. Yahoo `Adj Close` for the same date is $38.842846 because it also reflects dividend adjustments; it is appropriate for total-return calculations, not market capitalization. The earlier drafts incorrectly mixed split-adjusted shares with dividend-adjusted price and then temporarily treated the dividend-adjusted value as a raw close. The structured CSV now uses the correct split-adjusted Close/share basis.

Sources:
- [Walmart stock split history](https://stock.walmart.com/stock-data/stock-split-history)
- [Walmart announcement of 3-for-1 split](https://corporate.walmart.com/news/2024/01/30/walmart-announces-3-for-1-stock-split)
- [StatMuse daily WMT price history showing July 1, 2022 close](https://www.statmuse.com/money/ask/wmt-stock-price-july-2022)

The CI retrieval script now downloads daily Yahoo Finance observations for WMT and SPY from July 1, 2022 through July 3, 2023 using `yfinance` with `auto_adjust=False` and corporate-action fields enabled. It uses `Adj Close` for total return and `Close` for price-only return. The same adjusted-close convention is used for both securities; no separate dividends are added, avoiding double counting.

| Ticker | Start Adj Close (2022-07-01) | End Adj Close (2023-07-03) | One-year total return | Price-only return |
|---|---:|---:|---:|---:|
| WMT | $38.842846 | $50.917294 | **+31.0854%** | +29.0060% |
| SPY | $360.489594 | $426.487640 | **+18.3079%** | +16.4070% |

The daily source file and endpoint summary are generated by GitHub Actions as the `july-2022-historical-adjusted-prices` artifact. Yahoo Finance data is unofficial and may be revised. These are historical observed returns, not strategy results; the six-stock portfolio return cannot be calculated until all six companies' selections are known.

## Open validation items

1. Confirm the exact current-app STA definition and its required lagged balance-sheet inputs.
2. Reconcile Yahoo's Current Debt And Capital Lease Obligation and Long Term Debt And Capital Lease Obligation fields to Walmart's separately reported borrowings and finance-lease obligations.
3. Confirm whether the point-in-time EBIT field can be represented by filing-reported operating income for this historical snapshot. Label it as a proxy unless exact historical Yahoo parity is available.
4. Obtain a consistent dividend- and split-adjusted WMT and SPY price series for July 1, 2022 through July 3, 2023.
5. Once the price and debt mapping are resolved, recompute BM, EY, ROC, Altman Z and SNOA, then apply cross-sectional percentiles only after all six companies' inputs are available.

No strategy score, stock selection, or return claim is made from this single-company record.
