# Multi-snapshot backtest — research plan

## Purpose

Extend the July 1, 2025 single-snapshot pilot into a small repeated historical test. The goal is to evaluate whether the same four strategy variants (Risk, Valuation, Quality and Overall) produced useful selections across different market environments.

This is a research extension only. It does not change the Store or Fitting Room, and it does not change the main branch.

## Proposed pilot design

- Keep the same six companies: WMT, TGT, HD, LOW, COST and AZO.
- Use four calendar snapshot dates: July 1, 2022; July 1, 2023; July 1, 2024; and July 1, 2025.
- For market prices, use the first trading session on or after each snapshot date. For the one-year endpoint, use the first trading session on or after the following July 1.
- At each snapshot, use only annual financial information from filings accepted by the SEC on or before the snapshot date. If a filing was accepted after the market close on a trading day, treat it as available from the next trading session.
- Calculate each snapshot independently. Do not reuse July 2025 financial values for earlier snapshots.
- Apply the existing factor directions and category weights. Use filing-reported operating income consistently as the EBIT candidate for Earnings Yield, ROC and Altman Z, and label this as a proxy rather than claiming exact historical Yahoo EBIT parity.
- Rank the six companies within each snapshot, select the top three for each strategy, and equally weight the selected stocks.
- Measure stock and SPY performance with the same split- and dividend-adjusted price convention. Do not add dividends a second time.
- Exclude transaction costs, slippage and taxes in this exploratory version.

## Required outputs

1. A point-in-time input coverage register showing the filing and data availability for every ticker and snapshot.
2. A snapshot-level results file containing each company's factors, percentiles, strategy scores, ranks and subsequent one-year return.
3. A strategy-period summary showing top-three picks, portfolio return and SPY comparison for every snapshot.
4. A combined summary showing the distribution of results across periods (for example, average and median annual return, number of periods outperforming SPY, and worst/best period).
5. A Back Office view that lets the user choose a snapshot and company, while also showing cross-period strategy performance.

## Data and interpretation safeguards

- The current research inputs contain a fully assembled July 1, 2025 snapshot and its July 1, 2026 price endpoint only. Earlier snapshots require new point-in-time filing reconstructions and historical price observations.
- Never duplicate or shift the 2025 factor values to manufacture earlier observations.
- Keep a clear missing-data record. Do not silently substitute later filings, future financial information, or zero for unavailable values.
- The six names are drawn from the current app universe, so the multi-period exercise retains survivorship/current-universe bias.
- Percentiles will be relative to these six names, not the full category-based retail peer universe used by the app.
- Four periods and six companies remain a small exploratory sample, not statistical validation or evidence of predictive power.
- Preserve the existing one-period pilot as a baseline and do not change the Store or Fitting Room until the multi-period calculations and tests are validated.

## Current status

### Filing register

- Created `research/HISTORICAL_10K_AVAILABILITY_REGISTER.csv` with 24 company/snapshot rows covering all six tickers at all four proposed snapshot dates.
- Identified the latest annual 10-K fiscal period and filing date available before each snapshot. The selected filing dates are all well before July 1, so none of these annual filings is a same-day-after-close edge case.
- Added SEC filing document URLs and accession identifiers. The 2022–2024 SEC filing URLs were opened and checked for availability; the 2025 rows reuse the existing pilot references.

### Walmart — July 1, 2022

- Added the point-in-time snapshot row and four-year annual history for WMT. FY2022 and FY2021 10-K filings provide the annual balance-sheet, income-statement, cash-flow and gross-margin history. A June 3, 2022 10-Q provides the latest located pre-snapshot share count: 2,741,150,050 as of June 1, 2022.
- Reconstructed four annual FCF values (FY2022–FY2019), totaling $68,844 million; preliminary CFOA is 28.1157%. The four Yahoo-equivalent gross margins give MS 122.1494 and MG approximately +0.0013% per year.
- STA is reconstructed as (consolidated net income − operating cash flow) / total assets. This exactly reproduces the stored July 2025 WMT STA value and matches the scaled-total-accruals definition. July 2022 WMT STA is −4.1824%.
- Debt mapping follows the original SNOA code's Yahoo field names: $3,724m current debt and capital leases plus $39,107m long-term debt and capital leases = $42,831m. Finance leases are included; operating leases are excluded. EY's separate Yahoo `Total Debt` field is provisionally mapped to this sum pending archived Yahoo response parity.
- Corrected market-cap units using Yahoo's split-adjusted `Close` (not dividend-adjusted `Adj Close`) and split-adjusted shares. July 1, 2022 Close = $40.876667; shares = 8,223,450,150 after the 3-for-1 split adjustment; market cap = approximately **$336.147B**. Earlier drafts mixed price/share bases and have been corrected.
- Preliminary individual WMT ratios after these corrections: NWC/TA −2.5766%; STA −4.1824%; CFOA 28.1157%; SNOA 48.9921%; BM 24.7668%; EY 6.8419%; ROC 29.4107%; Altman Z 2.3581%; MS 122.1494; MG +0.0013%. These are not peer percentiles or strategy ranks. EBIT and some Yahoo-field mappings remain filing-based proxies.
- Automated Yahoo Finance/yfinance retrieval now captures exact daily WMT and SPY prices for July 1, 2022 to July 3, 2023. It uses split- and dividend-adjusted `Adj Close` for total return and does not add dividends separately:
  - WMT total return: **+31.0854%**; price-only return: +29.0060%.
  - SPY total return: **+18.3079%**; price-only return: +16.4070%.
- The endpoint summary is committed as `research/PILOT_2022_PRICE_ENDPOINTS_WMT_SPY.csv`. The full daily price series is generated and retained as the GitHub Actions artifact `july-2022-historical-adjusted-prices`. Yahoo data is unofficial and may be revised.
- Added automated checks for filing cutoffs, four-year FCF and margin calculations, STA, debt/lease mapping, market-cap share/price units, and adjusted return endpoint calculations. GitHub Actions passed **124 tests**; the full workflow also successfully retrieved and uploaded the adjusted-price series.

### Remaining work

- The three Walmart issues raised for investigation are now addressed for the July 2022 example. Exact historical Yahoo parity remains a caveat for debt and EBIT field mappings; STA is supported by the stored 2025 values and standard definition.
- No cross-sectional percentiles, strategy selections or portfolio results have been calculated from the WMT-only data.
- Next, reconstruct the same July 2022 point-in-time financial and share inputs for TGT, HD, LOW, COST and AZO, then retrieve their daily adjusted prices using the same Yahoo method. Only after all six companies have comparable inputs should we calculate factor percentiles, strategy selections and portfolio returns.
- After the July 2022 snapshot is complete, repeat the same process for July 2023, July 2024 and July 2025. Keep the existing Store and Fitting Room untouched until the multi-period results are validated.


### Target and Home Depot — July 1, 2022

- Added point-in-time balance-sheet and income-statement inputs for Target and Home Depot from their FY2021 10-K filings, both filed before the snapshot.
- Added the latest located pre-snapshot share counts from their May 2022 10-Q filings.
- Added four annual observations (FY2021–FY2018) for each company, including revenue, cost of revenue, operating cash flow, capex, reconstructed free cash flow, and gross margin. For Target, FY2019 operating cash flow includes discontinued operations as reported; this is retained rather than silently changing the reported total.
- Preliminary four-year FCF sums are $19,504m for Target and $51,986m for Home Depot. These are input checks only; no percentiles or strategy scores have been calculated.
- Target debt candidate is $13,720m (current portion of long-term debt and other borrowings plus long-term debt and other borrowings). Home Depot debt candidate is $40,086m (short-term debt, current installments of long-term debt, and long-term debt excluding current installments).
- Finance-lease mapping to the original Yahoo capital-lease fields remains unverified for both companies. The current debt candidates are explicitly flagged as provisional debt-only mappings; operating lease liabilities are not included as debt.
- Added tests for the two companies' filing cutoffs, share counts, balance-sheet inputs, STA arithmetic, four-year FCF/gross-margin history, and debt component totals.
- Files: `research/PILOT_2022_TGT_HD_SNAPSHOT_INPUTS.csv`, `research/PILOT_2022_TGT_HD_ANNUAL_INPUTS.csv`, and `research/tests/test_tgt_hd_2022_snapshot.py`.

### Remaining July 2022 work

- Reconstruct the same point-in-time financial and four-year annual history for Lowe's, Costco, and AutoZone.
- Verify finance-lease/debt field mapping for Target and Home Depot before finalizing SNOA and Earnings Yield inputs.
- Retrieve and validate adjusted daily price endpoints for all six stocks and SPY. The retrieval script has been expanded to all seven tickers; CI execution still needs to be confirmed.
- Only after all six companies have comparable inputs should we calculate factor percentiles, strategy selections, and portfolio returns.


### Lowe's — July 1, 2022

- Added the point-in-time balance-sheet and income-statement inputs from the FY2021 10-K filed March 21, 2022, plus the latest located pre-snapshot share count (639,128,830 shares as of May 24, 2022; disclosed in the May 27, 2022 10-Q).
- Added four annual observations (FY2021–FY2018) for revenue, cost of sales, operating cash flow, capex, reconstructed free cash flow, and gross margin. FY2018 cash-flow inputs use the earlier annual report available before the snapshot.
- Preliminary four-year FCF sum is $25,349m; CFOA input check is 56.7854%. No peer percentiles, factor ranks, or strategy selections have been calculated.
- Debt candidate is $24,727m (current maturities of long-term debt $868m plus long-term debt excluding current maturities $23,859m). Finance-lease mapping remains provisional and is not claimed to match archived Yahoo fields.
- Added research/PILOT_2022_LOW_SNAPSHOT_INPUTS.csv, research/PILOT_2022_LOW_ANNUAL_INPUTS.csv, and research/tests/test_low_2022_snapshot.py.

### Historical price validation note

- Yahoo's historical data can be revised between retrievals. The expanded-price tests therefore validate exact requested dates, ticker coverage, adjusted-close return arithmetic, and the no-double-counting convention rather than hard-coding a particular Yahoo return percentage. The earlier WMT/SPY endpoint figures remain the result of their earlier recorded retrieval and should not be treated as immutable provider values.


### July 1, 2022 snapshot — assembled and calculated

- Completed the point-in-time snapshot inputs for all six pilot companies: WMT, TGT, HD, LOW, COST and AZO. The historical close, share-count-adjusted market capitalization and price date are populated for every company.
- Retrieved daily Yahoo Finance/yfinance prices for all six stocks and SPY from July 1, 2022 through July 3, 2023. Exact start/end adjusted-close observations are recorded in `research/PILOT_2022_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv`; the full daily history is retained in the GitHub Actions artifact `july-2022-historical-adjusted-prices`.
- Calculated the ten factor values, six-company percentile ranks, Risk/Valuation/Quality/Overall scores, top-three selections and equal-weight forward returns. Results are recorded in `research/PILOT_2022_FULL_FACTOR_RESULTS.csv`, `research/PILOT_2022_STRATEGY_COMPARISON.csv` and `research/PILOT_2022_FULL_FACTOR_COMPARISON.md`.
- July 2022 top-three returns versus SPY (+18.3079%): Risk selected TGT/WMT/HD and returned +14.1227% (−4.1852 pp); Valuation selected AZO/COST/LOW and returned +18.8440% (+0.5362 pp); Quality selected COST/WMT/HD and returned +19.1351% (+0.8272 pp); Overall selected AZO/COST/HD and returned +13.7686% (−4.5393 pp).
- These are provisional research results, not a validated full-app backtest. Debt/lease mapping remains provisional for several companies, operating income is used as an EBIT proxy, Costco's gross-margin convention differs from its reported net-sales margin, and the sample retains current-universe/survivorship bias. One six-stock period cannot establish predictive power.
- Added tests for six-company coverage, price/market-cap completeness, endpoint return consistency, and strategy membership/return arithmetic. The research workflow will rerun against the completed artifacts.


### Historical input harmonization — completed for the four snapshots

- Standardized SNOA and EV debt to short-term borrowings + current maturities + long-term debt, excluding finance and operating leases from the debt measure in all 24 company/snapshot rows.
- Standardized EBIT for EY, ROC and Altman Z to filed operating income (AutoZone operating profit) across all snapshots. 2025 TGT, HD and COST were changed from mixed EBIT constructions to filed operating income candidates.
- Recalculated all affected ratios, six-company percentiles, category scores, overall scores and top-three strategy outcomes. Source inputs and the prior values are retained for audit.
- Added `HARMONIZED_POINT_IN_TIME_INPUTS.csv`, `HARMONIZED_FACTOR_RESULTS.csv`, `HARMONIZED_STRATEGY_COMPARISON.csv`, `HISTORICAL_INPUT_HARMONIZATION.md`, `harmonize_historical_inputs.py` and automated tests.
- Completed filing verification of finance lease current/noncurrent balances and preferred-stock evidence for all 24 selected 10-Ks. See `PREFERRED_STOCK_LEASE_VERIFICATION.md` and `PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv`. All finance lease amounts are captured separately and excluded from ordinary debt; preferred stock remains zero, with presentation-based evidence explicitly flagged for Walmart FY2022 and Home Depot.
- Remaining qualifications: historical Yahoo EBIT parity is not authenticated; other filing and price inputs have not been fully re-audited.
- The updated `MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv` and `.md` now show harmonized results; the original pre-harmonization strategy CSV is preserved separately.
- Back Office, Store and Fitting Room remain unchanged.

### July 1, 2025 snapshot — reused and included in four-period summary

- Confirmed the existing 2025 point-in-time filing manifest covers all six companies and that the selected annual 10-Ks were available before July 1, 2025.
- Reused the existing six-company 2025 factor reconstructions, point-in-time share-count inputs, and Yahoo adjusted-price endpoints for July 1, 2025 through July 1, 2026. The existing full-factor test checks percentile direction, score weights, all six names, the top-three picks, strategy returns and exact price dates.
- July 2025 strategy results: Risk LOW/COST/WMT +1.6591%; Valuation TGT/WMT/HD +13.0549%; Quality AZO/HD/LOW -5.9898%; Overall LOW/HD/AZO -5.9898%; SPY +22.0794%.
- The research validation workflow completed successfully after the July 2024 test correction; its offline test suite includes the 2025 full-factor pilot test.
- Created `research/MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv` and `.md` to consolidate all four snapshot periods. Added a test for period/strategy coverage and return arithmetic.
- The four-period summary is descriptive only. Debt/finance-lease mapping and the preferred-stock evidence have now been harmonized across all four snapshots. The 2025 issuer-level EBIT mappings were standardized to filed operating income/profit. Historical Yahoo EBIT parity and other data limitations remain, so this is not predictive validation.
- Store, Fitting Room, and Back Office UI remain unchanged; all changes are confined to the research branch.

### Reuse of completed 130-company point-in-time audit and 2022 expanded results

- **Do not repeat the July 1, 2022 filing-date/tradability audit.** The completed `POINT_IN_TIME_FILING_DATE_AUDIT.csv` contains 130 rows in the `original_130` cohort (plus 2 separately identified `new_10` entries in the audit file).
- Cross-checked the 130 original-cohort tickers against `PILOT_2022_EXPANDED_TWO_FACTOR_RESULTS.csv`: **all 130 of 130 are already present**. That results file contains 140 companies total: the 130 original cohort plus BRLT, HOUR, LVLU, BNED, DBGI, ESCA, ELA, LOVE, LIVE and SPWH.
- Therefore, the July 1, 2022 reduced two-factor calculation and its one-year forward-return panel already include the entire original 130-company cohort. Reuse those records as-is; do not rebuild or re-audit them.
- Remaining work, if time permits, is to improve/extend from this existing base (for example, additional annual snapshots or the full multi-factor strategy reconstruction). Clearly label that as additional work: the 140-company file is a July 2022 two-factor cross-sectional test, not a 130-company multi-year full-model backtest.
- Keep the completed audit, 2022 results, and identity-review flags intact. Do not overwrite verified work or merge the research branch into `main`.


## Original 130 company-by-company annual return panel (December 10, 2026)

A consolidated return panel has now been created at `research/ORIGINAL_130_COMPANY_ANNUAL_BACKTEST_RETURNS.csv`.

- 130 original-cohort tickers × four annual holding periods = 520 unique company-year rows.
- Holding periods begin July 1, 2022, July 1, 2023, July 1, 2024, and July 1, 2025; exits use the first available trading session on or after the one-year anniversary.
- The 124-company coverage-audit return panel supplies 496 rows. The six-company full-factor pilot supplies the remaining 24 rows (six tickers × four periods).
- 506 of 520 company-year rows have a usable return in the consolidated file; 14 are intentionally blank with `IDENTITY_REVIEW` status. These are GAP (2022–2024), GIFT (2022–2024), SHOE (2022–2025), and TLF (2022–2025). Do not substitute current ticker history for these without resolving historical security identity.
- SPY benchmark returns and excess returns are included where the company return is valid. The return source is adjusted-close data from Yahoo Finance and is unofficial/revisable.

Important distinction: this file completes the **individual-company return layer**, not the full-factor calculation layer. The 124-company SEC coverage file records annual filing eligibility and which of 19 input groups are present, but it is a coverage/availability register rather than a ready-made set of all ten factor values. Existing full-factor calculations for all four snapshots remain the six-company pilot (WMT, TGT, HD, LOW, COST, AZO). The 2022 expanded two-factor results remain a separate 140-company cross-sectional analysis. The next required work is to reconstruct/validate the full factor inputs and calculate the ten factor values and scores for the remaining original-cohort companies at each annual snapshot, using the existing filing/coverage data and preserving missing-input flags. Do not redo the July 2022 filing/tradability audit.


## Sample Back Office progress display

The research-branch Streamlit Back Office page now includes an "Original 130-company backtest progress" section. It displays the four-period company-return panel, usable-return count, unresolved identity-review rows, and a per-ticker four-year history. It explicitly distinguishes the six-company full-factor pilot from the broader individual-company return panel; the UI does not imply that all 130 have full factor scores yet. This is a research-branch-only sample-app update and does not modify the live Store or main branch.
