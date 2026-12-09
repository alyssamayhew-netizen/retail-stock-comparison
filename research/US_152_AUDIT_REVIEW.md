# US 152-company coverage audit review

**Audit run:** 48252956639  
**Branch:** `research/sec-pit-diagnostics`  
**Audit commit:** `40c158fbd0cacf53cc8e0f206c20aede55996dda`  
**Snapshots:** July 1, 2022; July 1, 2023; July 1, 2024; July 1, 2025  
**Universe:** 152 additional US tickers; the six-company pilot is excluded.

## Headline results

- **152/152** tickers matched a current SEC ticker record, with issuer names available for review.
- **0 SEC request errors** occurred.
- **147/152** companies had an eligible annual or transition report at all four snapshot dates (594 of 608 company-snapshot rows).
- **146/152** companies had both adjusted-close endpoints available at all four snapshot dates (592 of 608 rows).
- **142/152** companies had at least one candidate XBRL fact group with four-year history at each of the four snapshot dates. This is a narrow tag-presence diagnostic, not a claim that all 19 groups—or the same groups—were available and comparable.
- The median automated fact-group count was **16 of 19** at each snapshot. The mean increased from 15.43 in 2022 to 16.11 in 2025. Only three companies had all 19 candidate groups in any one snapshot.

## Companies with incomplete annual-report coverage

| Ticker | Annual-report snapshots | Explanation |
|---|---:|---|
| SN | 2/4 | Public trading began July 31, 2023; the 2022 and 2023-07-01 snapshots precede its listing / first eligible public-company annual-report history. |
| MSS | 2/4 | Began trading October 5, 2023; the 2022 and 2023-07-01 snapshots precede listing. |
| SVV | 2/4 | Began trading June 29, 2023. The 2022 snapshot predates listing, and its first eligible annual report was not filed by the July 1, 2023 snapshot. |
| PTRN | 0/4 | Began public trading September 19, 2025, after all four snapshot dates. |
| BOBS | 0/4 | Began public trading February 5, 2026, after all four snapshot dates. |

These are genuine point-in-time availability limits, not missing filings that should be filled with later information.

## Companies with incomplete adjusted-price endpoint coverage

| Ticker | Complete endpoint pairs | Explanation |
|---|---:|---|
| SN | 2/4 | Two snapshots precede its July 31, 2023 listing. |
| MSS | 2/4 | Two snapshots precede its October 5, 2023 listing. |
| SVV | 3/4 | The 2022 snapshot predates its June 29, 2023 listing. |
| PTRN | 0/4 | All four snapshot dates precede its September 19, 2025 listing. |
| BOBS | 0/4 | All four snapshot dates precede its February 5, 2026 listing. |
| GIFT | 1/4 | The issuer was publicly traded during all snapshot years, but Yahoo returns HTTP 404 for the former RSTN symbol. The current GIFT symbol supplies later data, but not the earlier adjusted-close endpoints needed for the 2022–2024 snapshots. |

### Giftify ticker-history note

Giftify's later SEC filing documents that its common stock traded OTC under RSTN from September 25, 2020, and under UBID from April 17, 2020; it traded under QMKR before that. The company's later SEC filing confirms that the final change to GIFT became effective October 28, 2024. The September 2024 announcement was an earlier announced timetable; use the later SEC filing's October 28 effective date for the audit.

Sources:
- SEC 2024 Form 10-K (ticker history): https://www.sec.gov/Archives/edgar/data/1760233/000164117225001500/form10-k.htm
- SEC 2025 Form 10-K (final GIFT effective date): https://www.sec.gov/Archives/edgar/data/1760233/000149315226010887/form10-k.htm

The audit's missing RSTN price history must not be relabelled as pre-IPO. The issuer was already public. Do not substitute unadjusted prices or quarterly high/low ranges for adjusted daily closes. The FinanceCharts history page labels its first numeric field **Adjusted Close**; the July 1, 2022 weekly observation is $0.90 (not $0.75), with reported volume 400. Because the available table is weekly rather than a verifiable daily series, it remains candidate-only. The July 7, 2023 and July 5, 2024 weekly observations report zero volume and remain rejected as daily endpoints. The corrected observations and dispositions are in `GIFT_PRICE_OBSERVATIONS.csv`.

## XBRL coverage caveats and manual-review overrides

The automated Company Facts scan checks standard US-GAAP and IFRS tags. It does not prove that the tag represents the intended economic measure, that the period is comparable, or that the value is usable in a formula. It can also miss values presented in filing-specific HTML statements or issuer extensions.

Two examples already manually reviewed:
- **GIFT, July 2022:** the eligible report is Form 1-K filed March 11, 2022. Automated standard-tag coverage is 0/19, but manual review of the audited statement document recovered 16/19 candidate groups. The financial statements are in a separate document, not the short primary cover document.
- **GROV, July 2022:** automated standard-tag coverage is 11/19; manual review of Legacy Grove's audited 2021 statements recovered 17/19 candidate groups.
- **HVT, July 2022:** automated standard-tag coverage is 13/19; manual review of the 2021 10-K recovered 17/19 candidate groups. The filing's EBIT line is labelled “income before interest and income taxes”; it explicitly reports no funded debt and no preferred stock issued. Short-term investments and minority interest remain not separately reported.

Those manual facts remain in `GIFT_GROV_MANUAL_FACTS.csv`, with source, treatment, and confidence notes. They should not be silently written into the current live scoring CSV: they describe historical 2021 financial statements, not the current period.

## Decision and next steps

1. Keep `retail_company_scores.csv` on `main` unchanged. The live app is a current-period comparison tool, not a historical snapshot engine.
2. Preserve the 152-company audit outputs and manual GIFT/GROV/HVT facts on this research branch.
3. Treat SN, MSS, SVV, PTRN, and BOBS gaps as point-in-time listing/report-availability constraints.
4. Investigate a daily historical price source for GIFT/RSTN if a complete historical backtest is pursued. Quiver's public page states that its daily adjusted-close history goes back to September 30, 2020, but the public table exposes only the latest 12 months and its raw daily API requires a paid plan. This is a possible lead, not a validated data source for the four snapshot endpoints. Also test whether Yahoo's current GIFT symbol returns pre-October-2024 history before relying on the old RSTN alias. Until daily adjusted closes are obtained and cross-checked, leave those endpoints missing.
5. If historical scoring is added later, build a separate point-in-time dataset with filing date, fiscal period, currency, ticker identity, price source, and manual treatment metadata. Reconcile factor definitions before calculating scores.

## Scope limitations

This is a coverage diagnostic, not a backtest. It does not establish complete semantic financial coverage, validate factor formulas, reconstruct the historical point-in-time company universe, or produce rankings or investment conclusions. Current-universe survivorship bias remains. Yahoo adjusted-close observations are indicative and can be revised.
