# US 152-company coverage audit review

**Latest audit run:** 48256163493 (completed successfully)  
**Branch:** `research/sec-pit-diagnostics`  
**Audit code commit:** `d1c9536d4d800784308b22e3e7b3f827bb4943fe`  
**Snapshots:** July 1, 2022; July 1, 2023; July 1, 2024; July 1, 2025  
**Universe:** 152 additional US tickers; the six-company pilot is excluded.

## Headline results

- **152/152** tickers matched a current SEC ticker record, with issuer names available for review.
- **0 SEC request errors** occurred.
- **147/152** companies had an eligible annual or transition report at all four snapshot dates (**594 of 608** company-snapshot rows).
- **147/152** companies had both adjusted-close endpoints available at all four snapshot dates (**595 of 608** rows). This is up from 146/152 in the previous audit because the current Yahoo Finance symbol `GIFT` successfully returned historical adjusted-close observations for the issuer's pre-rename period.
- **142/152** companies had at least one candidate XBRL fact group with four-year history at each of the four snapshot dates. This is a narrow tag-presence diagnostic, not a claim that all 19 groups—or the same groups—were available and comparable.
- The median automated fact-group count was **16 of 19** at each snapshot. The mean increased from **15.43** in 2022 to **16.11** in 2025 (15.64 in 2023; 16.03 in 2024). Only three companies had all 19 candidate groups in any one snapshot.
- The detailed audit files were uploaded as the `us-152-coverage-audit` artifact for run **48256163493**.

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

GIFT is no longer an exception. The refreshed run found both endpoint observations for all four snapshots using the current `GIFT` symbol.

### Giftify ticker-history and price-resolution note

Giftify's SEC filings document that its common stock traded OTC under RSTN from September 25, 2020, and under UBID from April 17, 2020; it traded under QMKR before that. The final change to Giftify and the `GIFT` symbol became effective October 28, 2024. The audit now queries the current `GIFT` symbol across the historical date range first and uses the former `RSTN` symbol only as a fallback. Yahoo returned historical adjusted-close observations under `GIFT` for every required endpoint:

| Snapshot | Start endpoint | Anniversary endpoint |
|---|---|---|
| 2022-07-01 | 2022-07-01 (`GIFT`) | 2023-07-03 (`GIFT`) |
| 2023-07-01 | 2023-07-03 (`GIFT`) | 2024-07-01 (`GIFT`) |
| 2024-07-01 | 2024-07-01 (`GIFT`) | 2025-07-01 (`GIFT`) |
| 2025-07-01 | 2025-07-01 (`GIFT`) | 2026-07-01 (`GIFT`) |

The old `RSTN` query still returns HTTP 404, but it no longer blocks price coverage because the current symbol returns the required historical observations. The historical SEC ticker evidence supports treating these as the same issuer's continuous public-company history, not as a pre-IPO period.

Sources:
- SEC 2024 Form 10-K (ticker history): https://www.sec.gov/Archives/edgar/data/1760233/000164117225001500/form10-k.htm
- SEC 2025 Form 10-K (final GIFT effective date): https://www.sec.gov/Archives/edgar/data/1760233/000149315226010887/form10-k.htm

The FinanceCharts weekly observations retained in `GIFT_PRICE_OBSERVATIONS.csv` remain candidate-only/rejected as daily endpoints; they are no longer needed to fill the audit's GIFT endpoint coverage. Do not substitute unadjusted prices or weekly high/low ranges for adjusted daily closes.

## XBRL coverage caveats and manual-review overrides

The automated Company Facts scan checks standard US-GAAP and IFRS tags. It does not prove that the tag represents the intended economic measure, that the period is comparable, or that the value is usable in a formula. It can also miss values presented in filing-specific HTML statements or issuer extensions.

Nineteen companies have now received manual review for the July 2022 snapshot:
- **PTON, July 2022:** automated standard-tag coverage is 14/19. Manual review of the fiscal-2021 10-K confirms $472.0 million of current marketable securities, $829.8 million of non-current convertible notes, and zero preferred stock after the IPO conversion. Current funded debt is recorded as zero because no current funded-debt line is presented; operating lease liabilities are excluded. The filing also separately discloses $46.1 million of property and equipment accrued but unpaid, so cash capex is not mistaken for total additions.
- **CPNG, July 2022:** automated standard-tag coverage is 14/19. Manual review of the 2021 10-K confirms reported current funded debt of $349.528 million (short-term borrowings plus current portion of long-term debt), long-term debt of $283.190 million, and zero preferred units outstanding. Gross profit is derived from revenue less cost of sales; short-term investments and minority interest remain not separately reported.
- **BARK, July 2022:** automated standard-tag coverage is 14/19. Manual review of the fiscal-2022 10-K adds directly reported statement values, including net PPE, accumulated deficit (as a labelled retained-earnings proxy), and explicit debt/preferred-stock context. Long-term debt is $76.190 million net of financing fees; no current funded-debt balance is separately presented. Short-term investments and minority interest remain not separately reported.
- **RENT, July 2022:** automated standard-tag coverage is 14/19 for the snapshot; manual review of the fiscal-2021 10-K adds $3.5 million of short-term financing as current debt and confirms zero preferred stock outstanding after the IPO conversion. The filing states none of the $260.8 million long-term debt was due within 12 months.
- **AOUT, July 2022:** automated standard-tag coverage is 14/19; manual review of the fiscal-2021 10-K supports zero current and long-term funded debt because no borrowings were outstanding under the revolving credit facility, and zero preferred stock because none was issued or outstanding. Short-term investments and minority interest remain not separately reported.
- **GIFT, July 2022:** the eligible report is Form 1-K filed March 11, 2022. Automated standard-tag coverage is 0/19, but manual review of the audited statement document recovered 16/19 candidate groups. The financial statements are in a separate document, not the short primary cover document.
- **GROV, July 2022:** automated standard-tag coverage is 11/19; manual review of Legacy Grove's audited 2021 statements recovered 17/19 candidate groups.
- **HVT, July 2022:** automated standard-tag coverage is 13/19; manual review of the 2021 10-K recovered 17/19 candidate groups. The filing's EBIT line is labelled “income before interest and income taxes”; it explicitly reports no funded debt and no preferred stock issued. Short-term investments and minority interest remain not separately reported.
- **BURL, July 2022:** automated standard-tag coverage is 13/19; manual review of the 2021 10-K recovered 17/19 candidate groups. Gross profit follows the company's stated net-sales-less-cost-of-sales definition; operating income is a clearly labelled derived proxy; total liabilities is derived from total assets less equity; preferred stock is explicitly zero. Short-term investments and minority interest remain not separately reported.
- **CATO, July 2022:** automated standard-tag coverage is 14/19; manual review of the 2021 10-K recovered 18/19 candidate groups. Gross profit follows the company's retail-sales-less-cost-of-goods-sold definition; the filing explicitly reports no credit-facility borrowings; total liabilities is derived from total assets less equity. Minority interest is not separately reported.
- **DG, July 2022:** automated standard-tag coverage is 14/19; manual review of the 2021 10-K recovered 16/19 candidate groups. Preferred stock is explicitly zero and total liabilities is derived from total assets less equity. Short-term investments and minority interest are not separately reported; current debt is left blank because the balance sheet does not provide a separate current carrying-value split.
- **BBW, July 2022:** automated standard-tag coverage is 14/19; manual review of the 2021 10-K recovered 18/19 candidate groups. Operating income is a clearly labelled derived proxy; the filing explicitly states there were no credit-facility borrowings; total liabilities is derived from total assets less equity. Minority interest is not separately reported.
- **FLXS, July 2022:** automated standard-tag coverage is 14/19; manual review of the 2021 10-K recovered 16/19 candidate groups. The filing reports a $3.5 million line of credit within long-term liabilities and no current funded-debt line. Short-term investments, minority interest and preferred stock remain not separately reported.
- **SGU, July 2022:** automated standard-tag coverage is 13/19; manual review of Star Group’s 2021 10-K recovered total liabilities as a clearly labelled derived amount ($575.659 million = total assets $853.863 million less partners’ capital $278.204 million). Because Star is a limited partnership, partners’ capital is not relabelled as shareholder equity or retained earnings.
- **ROST, July 2022:** automated standard-tag coverage is 14/19. Manual review of the fiscal-2021 10-K records gross profit and operating income calculations, zero current funded debt, reported long-term debt, explicit zero preferred stock, and derived total liabilities. Short-term investments and minority interest remain blank because the filing does not separately quantify them.
- **FIGS, July 2022:** automated standard-tag coverage is 14/19; manual review of the 2021 10-K supports zero current and long-term funded debt and zero preferred stock. Short-term investments and minority interest are not separately reported and remain blank.
- **RVLV, July 2022:** automated standard-tag coverage is 14/19 for the 2022 snapshot; manual review of the 2021 10-K confirms zero current and long-term funded debt because no line-of-credit borrowings were outstanding. Short-term investments, minority interest and preferred stock are not separately quantified.

**TGT, July 2022:** manual review of the eligible fiscal-2021 10-K records $4.985 billion of short-term investments, $171 million of current debt, $13.549 billion of long-term debt, and zero preferred stock. Debt includes finance leases but excludes operating leases; cash and cash equivalents also include the short-term investments and card-settlement receivables.

Those manual facts remain in `GIFT_GROV_MANUAL_FACTS.csv`, with source, treatment, and confidence notes. They should not be silently written into the current live scoring CSV: they describe historical 2021 financial statements, not the current period.

## Decision and next steps

1. Keep `retail_company_scores.csv` on `main` unchanged. The live app is a current-period comparison tool, not a historical snapshot engine.
2. Preserve the 152-company audit outputs and manual historical facts for AOUT, GIFT, GROV, HVT, BURL, CATO, DG, BBW, FLXS, SGU, ROST, FIGS, RVLV, RENT, BARK, CPNG, PTON, TGT, and WMT on this research branch.
3. Treat SN, MSS, SVV, PTRN, and BOBS gaps as point-in-time listing/report-availability constraints; do not fill them with later information.
4. The GIFT ticker-history issue is resolved for this audit's price endpoints by querying the current `GIFT` symbol first. Keep the SEC-supported ticker continuity note and the source-selection logic in the research code. If this becomes a formal backtest, independently validate the adjusted-close series and corporate-action treatment before calculating returns.
5. If historical scoring is added later, build a separate point-in-time dataset with filing date, fiscal period, currency, ticker identity, price source, and manual treatment metadata. Reconcile factor definitions before calculating scores.

## Scope limitations

This is a coverage diagnostic, not a backtest. It does not establish complete semantic financial coverage, validate factor formulas, reconstruct the historical point-in-time company universe, or produce rankings or investment conclusions. Current-universe survivorship bias remains. Yahoo adjusted-close observations are indicative and can be revised.


**WMT, July 2022:** manual review of the eligible fiscal-2022 10-K records $3.724 billion of current funded debt and $39.107 billion of long-term funded debt, including finance leases but excluding operating leases; $8.638 billion of noncontrolling interest is separately reported. Gross profit is derived from net sales less cost of sales, with a comparability caveat because Walmart classifies some distribution and occupancy costs in operating expenses.
