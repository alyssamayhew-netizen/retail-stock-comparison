# US 152-company coverage audit

## Scope

This first expansion audit covers the 152 additional US companies in `retail_company_scores.csv`. The six companies already used in the validated historical pilot (WMT, TGT, HD, LOW, COST and AZO) are excluded. Canadian and Bermuda listings are out of scope.

Four historical snapshots are checked: July 1, 2022; July 1, 2023; July 1, 2024; and July 1, 2025. The audit is designed to produce 608 company-snapshot rows.

## Files

- `research/US_152_COVERAGE_AUDIT_UNIVERSE.csv`: frozen 152-ticker input list with company and category.
- `research/us_152_coverage_audit.py`: SEC issuer, filing, candidate XBRL fact and Yahoo adjusted-price coverage diagnostic.
- `.github/workflows/us-152-coverage-audit.yml`: manual GitHub Actions workflow.
- `research/tests/test_us_152_coverage_audit.py`: unit tests for universe selection and date/identity selection rules.

## What the audit checks

1. Exact ticker match against the SEC's current ticker/exchange association file, preserving unmatched and ambiguous cases.
2. Latest 10-K-family filing with both its filing date and report period end no later than each snapshot date.
3. Presence of candidate standard US-GAAP XBRL facts for balance-sheet and income/cash-flow inputs relevant to the app's ten factors, including the number of annual periods available.
4. Yahoo adjusted-close observations on the first available trading session on/after each snapshot and one-year anniversary.

## SEC request identity

The SEC requires an identifying User-Agent with contact information. For privacy, the workflow reads this from a GitHub Actions repository secret named `SEC_USER_AGENT`; it does not ask for the email as a workflow input or store the address in the repository.

Before running the workflow, add the secret in the repository:

1. Open **Settings**.
2. Go to **Secrets and variables → Actions**.
3. Choose **New repository secret**.
4. Set the name to `SEC_USER_AGENT`.
5. Set the value to `RetailResearchAudit your-contact-email@example.com`, replacing the example with the authorized contact email.

The value should identify the project and provide a monitored contact address. Do not commit the email or paste it into workflow inputs. If the secret is missing, the workflow stops with a clear error before making SEC requests.

## Interpretation guardrails

- This is a coverage audit, not a score calculation or backtest.
- A standard XBRL tag being present does not prove it matches the economic definition used by the original app. Extension tags and filing presentation will need review.
- The current SEC ticker file is not a historical ticker ledger. Unmatched tickers require historical CIK/ticker evidence; they are not automatically discarded.
- Filing availability does not prove all ten factors can be reconstructed. Share counts, preferred stock, ordinary debt versus leases, cash definitions, and historical market capitalization require separate checks.
- Yahoo endpoint coverage is preliminary. Adjusted prices can be revised, and a successful endpoint check is not a full dividend/split return validation.
- The current 180-company universe creates survivorship/current-universe bias. This audit does not reconstruct historical delisted companies or a complete point-in-time retail universe.
- Missing data must remain missing. Do not substitute zero or silently renormalize factors without applying the documented app rules.

## Outputs after a successful run

- `US_152_COVERAGE_COMPANY_SUMMARY.csv`: one row per ticker.
- `US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv`: one row per ticker per snapshot.
- `US_152_COVERAGE_AUDIT.md`: concise audit scope, SEC mapping counts and limitations.

## Run

From the repository's Actions tab, select **US 152-company coverage audit**, choose **Run workflow** on `research/sec-pit-diagnostics`, and start the workflow. The workflow reads the SEC contact identity from the `SEC_USER_AGENT` repository secret. The resulting CSVs and Markdown report are uploaded as a 30-day workflow artifact.
