# Original 130 SEC candidate review — first expanded diagnostic

**Scope:** 124 non-pilot companies × four point-in-time snapshots (July 1, 2022–2025) × 19 candidate input groups. The six-company pilot remains separately handled in the harmonized dataset.

## Grid and first-pass selection

- Expected company/snapshot/input cells: **9,424**.
- First-pass candidate rows: **7,401**.
- Missing or no valid as-of/annual-period input: **1,466**.
- Balance-sheet candidates more than 550 days old at the snapshot: **557**.
- The candidate rows are not yet company-level validated. The review flag means the tag, units, filing context, fiscal period, and accounting meaning still need review.

The 550-day stale threshold is a diagnostic rule, not an accounting standard. Stale rows are retained for traceability but should not be treated as approved inputs without review.

## Coverage by input group

| Input group | Candidate review | Missing | Stale >550d | Total |
|---|---:|---:|---:|---:|
| short_term_investments | 62 | 373 | 61 | 496 |
| minority_interest | 88 | 353 | 55 | 496 |
| preferred_stock | 225 | 214 | 57 | 496 |
| current_debt | 210 | 144 | 142 | 496 |
| total_liabilities | 355 | 141 | 0 | 496 |
| long_term_debt | 281 | 96 | 119 | 496 |
| gross_profit | 427 | 69 | 0 | 496 |
| operating_income_candidate | 461 | 35 | 0 | 496 |
| net_ppe | 422 | 10 | 64 | 496 |
| capex | 488 | 8 | 0 | 496 |
| retained_earnings | 491 | 5 | 0 | 496 |
| equity | 476 | 5 | 15 | 496 |
| operating_cash_flow | 492 | 4 | 0 | 496 |
| cash | 449 | 3 | 44 | 496 |
| revenue | 494 | 2 | 0 | 496 |
| current_assets | 495 | 1 | 0 | 496 |
| current_liabilities | 495 | 1 | 0 | 496 |
| net_income | 495 | 1 | 0 | 496 |
| total_assets | 495 | 1 | 0 | 496 |

## Important interpretation

- Four added categories (short-term investments, minority interest, preferred stock, and net PPE) are now included in the review's balance-sheet classification. An earlier review-script version omitted them from candidate selection; this has been corrected.
- Short-term investments and minority interest are frequently not separately reported. Absence is not proof of zero.
- Preferred stock may be zero, but absence of a tag is not enough to conclude zero. The six-company pilot uses issuer filing evidence and explicit assumptions where applicable.
- Debt fields are the most problematic core inputs: current debt and long-term debt contain many missing or stale candidates. These require company-level filing review and harmonized treatment before SNOA/EV calculations.
- Annual flow candidates are filtered to approximately 330–400 days to avoid selecting quarterly or partial-year values. This still requires fiscal-period and filing-date review.
- No full ten-factor score or strategy result is calculated from this diagnostic alone.

## Next steps

1. Review high-impact debt, liabilities, preferred stock, and minority-interest tags against each issuer's filing.
2. Harmonize annual income/cash-flow periods and balance-sheet dates.
3. Combine validated 124-company inputs with the six-company harmonized pilot to build the 520-row factor-input panel.
4. Calculate the ten factors, cross-sectional percentiles, strategy scores, and top-three forward returns for each annual snapshot.
