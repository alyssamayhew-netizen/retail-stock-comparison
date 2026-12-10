# US 152-company historical coverage audit

Preliminary diagnostic for the 152 additional US tickers; the six-company pilot is excluded.

## Scope

- Snapshots: July 1, 2022, 2023, 2024 and 2025.
- SEC issuer matching: exact ticker match against the current SEC ticker/exchange file.
- Filing coverage: latest eligible 10-K, 20-F, 40-F, or 1-K annual/transition report with filing date and report period end on/before each snapshot.
- Financial coverage: candidate US-GAAP and IFRS XBRL tag presence; not proof of semantic comparability or formula readiness.
- Price coverage: Yahoo adjusted-close observation on/after each snapshot and one-year anniversary, within seven calendar days; documented ticker aliases and pre-IPO periods are identified.

## SEC issuer matching

- MATCHED_CURRENT_SEC_TICKER_REVIEW_NAME: 152

## Limitations

- SEC ticker associations are current, not a historical ticker ledger. Unmatched issuers need historical identity evidence.
- Company Facts contains standard taxonomy facts only; issuer-specific extensions and statement presentation require review.
- IFRS tags are diagnostic candidates only; currency units and accounting bases must not be combined without normalization.
- IPO dates are manually sourced for flagged issuers and recorded with source URLs in the detailed CSV.
- Tag presence does not validate debt/lease treatment, preferred stock, share counts, historical market capitalization, or formula semantics.
- Company one-year returns use Yahoo adjusted close; the series is unofficial, may be revised, and may not fully capture delisting proceeds.
- The equal-weight universe return uses companies with available endpoints in each period; the included company count is shown for every period.
- This is a company-level performance backtest of the fixed current universe, not a historical factor-ranking or stock-selection strategy. The six-company factor-strategy pilot remains separate.
- Current-universe survivorship bias remains. This audit does not reconstruct a point-in-time universe.
- No factor scores or rankings are produced for the 152-company audit universe.

## Outputs

- US_152_COVERAGE_COMPANY_SUMMARY.csv
- US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv
- US_152_COMPANY_BACKTEST_RETURNS.csv
- US_152_COMPANY_BACKTEST_SUMMARY.csv
- US_152_UNIVERSE_BACKTEST_SUMMARY.csv
