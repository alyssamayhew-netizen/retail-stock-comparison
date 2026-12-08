# Historical formula-input availability audit

## Current data-source decision

The current workflow uses the SEC's downloadable **Financial Statement Data Sets** rather than automated Company Facts API requests. The quarterly ZIP archives are public browser downloads and do not require an API key, account, or personal email for manual downloading.

Official sources:
- [SEC Financial Statement Data Sets](https://www.sec.gov/dera/data/financial-statement-data-sets.html)
- [SEC data dictionary (PDF)](https://www.sec.gov/files/financial-statement-data-sets.pdf)

The SEC describes the data as numeric information from primary financial statements, presented as filed. Each quarterly ZIP contains four tab-delimited tables: SUB (submission metadata), NUM (numeric facts), TAG (tag definitions), and PRE (statement presentation). The SEC warns that the extracted data may contain errors and is not a substitute for reviewing the underlying filing.

The dataset was reprocessed in December 2024 to use the Commission-rendered primary financial statements. The table layout stayed the same except for a new NUM `segments` field. Because of this processing change, the parser must preserve archive vintage and source metadata, and we must be cautious about comparisons across the change.

## Current parser and rules

`research/sec_bulk_dataset_audit.py` reads ZIPs already downloaded to the user's computer. It makes no network requests and does not require an SEC User-Agent.

The initial diagnostic:
- matches issuers using exact, reviewed legal-name aliases from SUB (not a current ticker-to-CIK lookup);
- reports a mapping only when an alias resolves to one CIK in the supplied archives;
- considers annual forms 10-K, 20-F, and 40-F;
- uses the SUB filing date as the first availability cutoff and also preserves acceptance timestamp;
- considers NUM duration facts with `qtrs=4` and instant facts with `qtrs=0`;
- restricts the first pass to standard `us-gaap/` taxonomy facts, USD units, consolidated rows with no coregistrant, and no dimensional segments;
- retains accession, filing/acceptance date, fiscal period end, selected tag/value, and source archive;
- selects the latest eligible period end, then latest filing/acceptance for each candidate tag.

These are conservative coverage rules, not a complete XBRL context reconstruction. The quarterly archives must collectively include all relevant submissions filed by each snapshot. A missing observation in the supplied files may mean the relevant quarter archive was not supplied; it does not prove the company failed to disclose the item. The first run should therefore audit the archive list and filing-date coverage before interpreting gaps.

Start with the six-company data-plumbing sample (WMT, TGT, COST, HD, LOW, AZO) and the July 1, 2025 snapshot. Only after the parser and archive coverage are validated should we expand to all snapshots and the 19-company pilot.

## Formula requirements mapped to current app calculations

| App formula | Historical inputs required | Important limitation |
|---|---|---|
| NWC / TA | Current assets, current liabilities, total assets | Balance-sheet instant facts; classified/unclassified balance sheets and tag choices need review |
| STA | Net income, operating cash flow, total assets | Annual duration for income/cash flow; total assets instant at fiscal year-end |
| SNOA | Total debt, total equity, cash, total assets | Debt must include current and long-term debt consistently; equity definition must match app |
| CFOA | Sum of the four most recent annual FCF values (operating cash flow less capex) divided by the latest annual-balance-sheet Total Assets available at the snapshot, matching the original Yahoo annual `balance_sheet` series | The original code uses the latest observation in Yahoo's annual `balance_sheet` series, not the oldest asset value in the four-year FCF window. Quarterly 10-Q balance sheets are excluded under the annual-only V1 convention; capex mapping still needs review |
| BM | Common equity and historical market capitalization | Requires historical share price × matching shares outstanding; today's market cap is invalid |
| Earnings Yield | EBIT and historical enterprise value | Requires historical market cap plus debt/cash; operating income is only a candidate EBIT proxy |
| ROC | EBIT / (Net PPE + Net Working Capital) | The original app's denominator is explicitly Net PPE plus NWC; historical EBIT mapping still needs review |
| MS | Four annual gross margins | Gross profit and revenue must use matching annual periods/units |
| MG | Three consecutive annual gross-margin growth ratios | Requires four annual gross-margin observations and careful zero/negative denominator handling |

## What we must not do

- Do not use fiscal-year-end facts before their filing date.
- Do not use filings submitted after the snapshot, including later amendments/restatements.
- Do not mix 10-Q year-to-date durations with full-year 10-K durations.
- Do not combine dimensional or co-registrant facts with consolidated totals.
- Do not use current market capitalization or current shares to recreate historical BM/EY/ROC.
- Do not silently substitute operating income for EBIT, or a different debt/equity definition for the app's input.
- Do not interpret missing coverage as zero or calculate a strategy score when required inputs are missing or incompatible.
- Do not describe this fixed-current-universe pilot as survivorship-free.

## Remaining validation gates

1. Validate the exact legal-name-to-CIK matches in the SUB archives for the six sample issuers.
2. Confirm the supplied quarterly archives cover every relevant filing up to each July 1 cutoff.
3. Review TAG labels/documentation and PRE statement placement for each candidate concept; a tag's presence alone is not formula approval.
4. Reconcile the live app's Yahoo-derived formula definitions to the selected SEC inputs.
5. Obtain defensible historical market prices, shares, dividends, splits, and benchmark returns before calculating BM, Earnings Yield, or realized portfolio returns.
6. Only then consider historical scores and recommendations.

The broader 19-company pilot remains a fixed subset of the current app universe and therefore has survivorship/current-universe selection bias. A reduced-formula research comparison may be the honest result if some inputs cannot be reconstructed.
