# Walmart — July 1, 2025 historical input pilot

This is the first company-level historical formula-input reconstruction. It is deliberately separate from the six-company score table and does **not** produce a Risk, Valuation, Quality, or Overall rank.

## Point-in-time evidence

- Snapshot: July 1, 2025.
- Latest annual filing: FY2025 Form 10-K filed March 14, 2025.
- Latest available share-count cover-page disclosure before the snapshot: 7,980,418,164 shares as of June 4, 2025, reported in the 10-Q for the quarter ended April 30, 2025 (filed June 6, 2025).
- July 1, 2025 market price: Yahoo split-adjusted Close $98.239998; dividend-adjusted Adj Close $97.192757.
- Raw `Close` is used for market capitalization; `Adj Close` is reserved for the holding-period return calculation.

The two source files contain the raw annual financial inputs and snapshot balance/market inputs. Amounts are USD millions except share count and per-share prices.

## Annual financial inputs

The FY2025 10-K reports FY2025, FY2024, and FY2023 results. The FY2024 10-K supplies FY2022 data. Free cash flow is company-reported operating cash flow less payments for property and equipment. Gross profit is net sales less cost of sales.

| Fiscal year | Net sales | Gross profit | Net income | Operating cash flow | Capex | Free cash flow | Total assets |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025 | 674,538 | 162,785 | 20,157 | 36,443 | 23,783 | 12,660 | 260,823 |
| 2024 | 642,637 | 152,495 | 16,270 | 35,726 | 20,606 | 15,120 | 252,399 |
| 2023 | 605,881 | 142,160 | 11,292 | 28,841 | 16,857 | 11,984 | 243,197 |
| 2022 | 567,762 | 138,762 | 13,940 | 24,181 | 13,106 | 11,075 | 244,860 |

## Formula calculations


| Formula | Result | Status |
|---|---:|---|
| NWC / Total Assets | -6.5661% | Verified against the manually checked SEC input file |
| STA | -6.2441% | Verified against the manually checked SEC input file |
| CFOA | 20.7625% | Reconstructed from four annual company-reported FCF values divided by FY2022 total assets; reconcile FCF definition to the notebook/Yahoo field |
| Margin Stability (MS) | 55.4727 | Calculated from four annual gross margins using gross profit / net sales; denominator reconciliation pending |
| Margin Growth (MG) | -0.4210% | Geometric mean of the three consecutive annual gross-margin growth factors using gross profit / net sales; denominator reconciliation pending |
| SNOA | 48.8649% | Candidate only; debt definition must be reconciled to the live app's Yahoo field |
| Book-to-Market (BM) | 11.6089% | Candidate only; uses common stock equity and reconstructed July 1 market cap |
| Earnings Yield | 3.6053% | Candidate only; uses operating income as EBIT proxy and reconstructed EV |
| Return on Capital (ROC) | 23.0269% | Candidate only; uses operating income and debt + total equity gross minority - cash as invested capital |

### Formula inputs and caveats

- **NWC / TA:** (current assets - current liabilities) / total assets.
- **STA:** (net income - operating cash flow) / total assets.
- **CFOA:** sum of FY2025–FY2022 free cash flow divided by FY2022 total assets. Four-year FCF sum = $50,839 million. Walmart defines FCF as operating cash flow less property-and-equipment payments; reconcile that definition to the notebook/Yahoo FCF field before approval.
- **MS:** mean of the four gross margins divided by their sample standard deviation. Gross margin here is gross profit / net sales, matching Walmart's own reported gross-profit-rate definition; we still need to confirm this denominator matches the exact notebook/Yahoo calculation.
- **MG:** geometric mean of the three annual gross-margin growth factors, minus one, using the same gross profit / net sales definition. This remains provisional until the notebook denominator is confirmed.
- **SNOA candidate:** total debt candidate is built from short-term borrowings ($3,068m) + current maturities of long-term debt ($2,598m) + long-term debt ($33,401m) = $39,067m. The company's separate debt note reports $35,999m total debt, excluding short-term borrowings. The live app's Yahoo `Total Debt` mapping must be reconciled before this candidate can be approved.
- **BM candidate:** market cap = $98.239998 × 7,980,418,164 shares = approximately $783,996.264m. Common stock equity = $91,013m.
- **Earnings Yield candidate:** operating income ($29,348m) is used as an EBIT proxy. Candidate EV = market cap + candidate debt - cash = approximately $814,026.264m.
- **ROC candidate:** invested capital is provisionally calculated as candidate debt + total equity gross minority interest - cash = $127,451m. This is not yet proven equivalent to the live app's Yahoo Invested Capital field.

## Decision

This reconstructs a meaningful set of point-in-time inputs for one company and demonstrates that four years of cash flow and gross-margin history can be recovered from filed annual reports. It does **not** yet validate all Yahoo-derived formula definitions. The three candidate valuation metrics and SNOA remain unapproved pending exact reconciliation to the notebook/live-app field definitions. No percentiles, strategy scores, or recommendations are calculated from this one-company record.

## Primary sources

- FY2025 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm
- FY2024 Form 10-K: https://www.sec.gov/Archives/edgar/data/104169/000010416924000056/wmt-20240131.htm
- FY2026 Q1 Form 10-Q (filed June 6, 2025): https://www.sec.gov/Archives/edgar/data/104169/000010416925000090/wmt-20250430.htm
- Price endpoints: committed Yahoo Finance adjusted-price pilot file `YAHOO_PRICE_PILOT_2025_2026.csv`
