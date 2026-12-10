# Original 130-company historical factor-input coverage diagnostic

**Scope:** Original 130-company cohort only; 4 annual snapshots (July 1, 2022–2025).  
**Coverage panel:** 496 company-snapshot rows (124 companies × 4 snapshots). The six-company harmonized pilot is separate and contributes the remaining 24 rows to the 520-row cohort target.

## What this establishes

The existing SEC coverage file records whether candidate standard XBRL tags appear for each input group. Across the 496 rows, common operating and balance-sheet concepts have high candidate-tag presence. This is a useful prioritization signal for extraction and review.

## What it does not establish

- These are **candidate tag-presence counts**, not validated financial values.
- It does not establish correct units, consolidated context, filing availability, fiscal-period comparability, or accounting meaning.
- It does not validate debt/lease classification, preferred stock, minority interest, historical market capitalization, or share counts.
- It does not authorize calculation of full factor scores or strategy rankings.

## Snapshot coverage

| Snapshot | Rows | Average candidate groups present per company |
|---|---:|---:|
| 2022-07-01 | 124 | 15.88 / 19 |
| 2023-07-01 | 124 | 16.10 / 19 |
| 2024-07-01 | 124 | 16.21 / 19 |
| 2025-07-01 | 124 | 16.30 / 19 |

## Main extraction priorities

1. **Gross profit (86.1%)** — important for MS and MG; verify alternate gross-profit concepts and period alignment.
2. **Operating income (92.9%)** — a candidate EBIT proxy for EY/ROC/Altman inputs, not a silent substitute for EBIT.
3. **Debt and liabilities** — current debt (71.0%), long-term debt (80.6%), and total liabilities (71.6%) need consistent concept selection and lease treatment.
4. **Short-term investments (32.7%) and minority interest (28.8%)** — frequent gaps need explicit review, not automatic zero-filling.
5. **Preferred stock (56.9%)** — inspect the reported value and filing context; tag presence alone is not a balance.

## Next processing step

Extract actual point-in-time values from the eligible annual filings for the original 124 non-pilot companies, preserving filing date, period end, units, tag, accession, and source. Then validate each input group against the filing presentation before calculating any factor. Keep the six-company harmonized pilot unchanged and do not repeat the completed July 2022 eligibility audit.

Detailed counts are in `ORIGINAL_130_FACTOR_INPUT_COVERAGE_DIAGNOSTIC.csv`.
