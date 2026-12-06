# Historical formula-input availability audit

## Why this is the next gate

The SEC Company Facts API is free and requires no API key. It aggregates facts from standard taxonomies (such as US-GAAP) and only facts applying to the entire filing entity; custom company extensions and dimensional facts are outside that aggregate. Therefore, a missing Company Facts tag is not proof that a company never disclosed the item. See the [SEC API documentation](https://www.sec.gov/search-filings/edgar-application-programming-interfaces).

The API records each fact's filing date, form, accession, unit, and reporting period. We use filing date—not fiscal period end—to decide whether a fact was available at a historical snapshot.

## Conservative selection rules

`research/sec_fact_selection.py` implements the first selection gate:

- only annual forms (10-K, 20-F, 40-F);
- filing date and reporting period end must both be on/before the snapshot;
- duration facts must span 330–400 days (to reject quarterly and year-to-date values);
- instant facts must have no duration start date;
- if the same period/unit was amended, use the latest version filed by the snapshot;
- preserve the accession and original fact fields for audit.

This is a conservative annual-fact selector, not a full XBRL context parser. Formula inputs still require tag-definition, unit, fiscal-year, and company-specific review.

## Formula requirements mapped to current app calculations

| App formula | Historical inputs required | Important limitation |
|---|---|---|
| NWC / TA | Current assets, current liabilities, total assets | Balance-sheet instant facts; current assets/liabilities may be absent for classified or unclassified presentations |
| STA | Net income, operating cash flow, total assets | Annual duration for income/cash flow; total assets instant at fiscal year-end |
| SNOA | Total debt, total equity, cash, total assets | Debt must include current and long-term debt consistently; total equity definition must match the app |
| CFOA | Four annual FCF values (operating cash flow less capex) and starting total assets | Needs four comparable annual cash-flow periods; FCF is not guaranteed to be a standard reported tag |
| BM | Common equity and historical market capitalization | Requires historical share price × matching shares outstanding; today's market cap is invalid |
| Earnings Yield | EBIT and historical enterprise value | Requires historical market cap plus debt/cash; operating income is only a candidate EBIT proxy and must be reconciled |
| ROC | EBIT and invested capital | Yahoo's Invested Capital definition must be reconciled before substitution |
| MS | Four annual gross margins | Gross profit and revenue must use matching annual periods/units |
| MG | Three consecutive annual gross-margin growth ratios | Requires four annual gross-margin observations and careful zero/negative denominator handling |

## What we must not do

- Do not use fiscal-year-end facts before their filing date.
- Do not use facts from filings after the snapshot, including later restatements.
- Do not mix a 10-Q year-to-date duration with a 10-K full-year duration.
- Do not use current market capitalization or current shares to recreate historical BM/EY/ROC.
- Do not silently substitute operating income for EBIT, total debt for a different debt definition, or custom formulas for Yahoo-derived values.
- Do not calculate a strategy score if required inputs are missing or incompatible.

## Pilot sequence

Start with WMT, TGT, COST, HD, LOW, and AZO as a six-company data plumbing sample. If the SEC facts can be retrieved and mapped correctly, expand to the remaining 13 pilot names. The broader 19-company pilot is still only a fixed subset of the live app's current US universe and has survivorship/current-universe selection bias.

A practical outcome of this audit may be that some formula families can be reconstructed while others cannot. In that case, show a clearly labelled reduced-formula research comparison or company-level retrospective comparison; do not claim it is the exact full app score.

## Automated SEC pilot coverage check

`research/sec_pilot_coverage.py` is the next audit utility. With an identifying SEC User-Agent (contact email), it:

1. downloads the SEC's current ticker/exchange association file;
2. resolves each existing pilot ticker to a current CIK (unmatched tickers remain unmatched);
3. fetches Company Facts once per matched CIK;
4. checks each candidate input group at each July 1 snapshot using the conservative annual fact selector;
5. selects only standard US-GAAP facts reported in USD (no silent EUR/unit mixing or issuer-extension substitution);
6. writes issuer mapping and fact-coverage CSVs, including selected value, unit, taxonomy, filing date, period, and accession for review.

Run:

```bash
export SEC_USER_AGENT="Research Project contact@example.com"
python research/sec_pilot_coverage.py
```

The current SEC ticker file is used only to identify the present issuer for each already-selected live-app ticker. It is **not** evidence of the ticker's historical identity or listing status. Review each SEC issuer name against the pilot before accepting the mapping. Candidate tag presence is only a coverage signal; selected values are raw filing observations, not yet approved formula inputs. The script does not establish formula equivalence, compute historical market capitalization, or produce a backtest result.

The SEC API documentation says Company Facts is public and does not require an API key, but the aggregate includes standard-taxonomy facts applying to the filing entity and omits custom extensions/dimensional disclosures. See the [SEC API documentation](https://www.sec.gov/search-filings/edgar-application-programming-interfaces).
