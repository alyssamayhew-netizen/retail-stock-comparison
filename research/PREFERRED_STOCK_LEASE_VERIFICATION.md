# Preferred stock and finance lease verification — four snapshots

## Scope and method

Reviewed the original SEC Form 10-K selected for each company and snapshot in `HISTORICAL_10K_AVAILABILITY_REGISTER.csv`: 24 filings in total. The values below are the fiscal-year-end balances in each eligible annual filing, not balances as of the July 1 strategy snapshot date.

All monetary values are USD millions. Finance lease amounts are recorded as current and noncurrent balances where the filing's lease note provides those classifications. AutoZone reports in thousands; those figures were divided by 1,000. The full source filing URL and the exact note/section are included in `PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv`.

## Finance lease liabilities verified

Each cell is **current / noncurrent**. These amounts were previously missing from some source extracts or incorrectly left at zero. They are now fully captured in the normalized inputs.

| Company | July 2022 snapshot | July 2023 snapshot | July 2024 snapshot | July 2025 snapshot |
|---|---:|---:|---:|---:|
| Walmart | 511 / 4,243 | 567 / 4,843 | 725 / 5,709 | 800 / 5,923 |
| Target | 108 / 1,967 | 129 / 1,943 | 119 / 1,894 | 136 / 2,025 |
| Home Depot | 198 / 3,038 | 231 / 3,054 | 268 / 3,000 | 272 / 2,749 |
| Lowe's | 103 / 563 | 86 / 477 | 87 / 422 | 87 / 388 |
| Costco | 72 / 980 | 245 / 1,383 | 129 / 1,303 | 147 / 1,351 |
| AutoZone | 89.932 / 186.122 | 92.877 / 217.428 | 86.916 / 200.702 | 115.559 / 283.882 |

**Important accounting detail:** several issuers classify finance lease liabilities within ordinary balance-sheet captions such as current maturities of long-term debt, long-term debt, accrued expenses or other long-term liabilities. The lease footnote identifies the finance-lease portion. Those amounts are now separately captured for audit, but remain excluded from the model's ordinary-debt input under the standardized debt-only convention.

## Preferred stock verification

The preferred-stock amount is **zero for all 24 company/snapshot rows**. The strength of the filing evidence differs slightly:

| Company | Verification result |
|---|---|
| Walmart | FY2023–FY2025 filings explicitly report no preferred shares issued or outstanding. FY2022 statements show no preferred-stock balance, but the FY2022 filing does not provide a separate no-shares attestation; this is marked as a presentation-based zero. |
| Target | Explicitly reports that no preferred shares were issued or outstanding in each filing's periods presented. |
| Home Depot | The 10-K equity sections report common stock and other common-equity accounts, with no preferred-stock class or balance presented. Marked as a presentation-based zero, not an explicit no-shares attestation. |
| Lowe's | Explicitly reports authorized preferred shares but none issued or outstanding. |
| Costco | Explicitly reports no preferred shares issued or outstanding. |
| AutoZone | Explicitly reports authorized preferred shares but no shares issued. |

The two presentation-based cases (Walmart FY2022 and Home Depot) are not mislabelled as explicit no-shares confirmations. The detailed register preserves this distinction.

## Effect on the model

- The preferred-stock input remains zero for every company and period, so the preferred-stock component of EV and SNOA does not change.
- The newly verified finance lease amounts do **not** enter ordinary debt, SNOA or enterprise value under the adopted debt-only convention. The factor scores and strategy selections therefore remain unchanged.
- This verification closes the missing-data gap; it does not change the model's accounting convention.

## Files updated

- `PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv`: 24 rows with fiscal period, preferred-stock evidence status, finance lease current/noncurrent amounts, note reference and original SEC 10-K URL.
- `HARMONIZED_POINT_IN_TIME_INPUTS.csv`: now contains verified current, noncurrent and total finance lease liabilities, plus preferred-stock evidence.
- `harmonize_historical_inputs.py`: rebuilds the normalized input file from the verification register.
- `tests/test_preferred_stock_lease_verification.py`: checks 24-row coverage, source links, lease arithmetic, evidence status and expected nonzero lease balances.

## Remaining qualifications

- Historical Yahoo EBIT parity remains unverified; filed operating income/profit is still a consistent proxy.
- Debt line-item classifications can differ by issuer. This work identifies and removes finance lease liabilities from the ordinary-debt measure but is not a full independent audit of every debt footnote.
- The fixed six-company sample has survivorship/current-universe bias; four annual periods are far too few to establish predictive power or statistical significance.
- Existing STA, CFOA, MS and MG histories, market capitalization, point-in-time share counts, liabilities and Yahoo adjusted-close returns are retained rather than rebuilt.
- No transaction costs, slippage, taxes, cash drag or rebalancing are modelled. This is research, not investment advice.
