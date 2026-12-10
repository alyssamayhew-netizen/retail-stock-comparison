# Manual historical coverage review: AOUT, BARK, BBW, BURL, CATO, CPNG, DG, FIGS, FLXS, GIFT, GROV, HVT, PTON, RENT, ROST, RVLV, SGU, and TGT, and WMT

**Branch:** `research/sec-pit-diagnostics`  
**Review date:** 2026-12-10  
**Scope:** The July 1, 2022 historical snapshot only. The main app and `retail_company_scores.csv` are not modified.

## Executive result

The automated SEC Company Facts scan understated historical coverage for Giftify and Grove because it did not capture Giftify's Regulation A Form 1-K or connect Grove's pre-merger audited financial statements in its April 18, 2022 S-4/A to the post-merger public ticker. Manual review also recovered and reconciled filing-level values and carefully labelled calculations for AOUT, BARK, BBW, BURL, CATO, CPNG, DG, FIGS, FLXS, GIFT, GROV, HVT, PTON, RENT, ROST, RVLV, SGU and TGT.

| Ticker | Automated candidate groups | Manually reviewed groups | Explanation |
|---|---:|---:|---|
| RENT | 14 / 19 (2022 snapshot) | Filing-level review | The 2022 10-K separately reports $3.5 million of short-term financing within current liabilities and confirms no preferred shares remained outstanding after the IPO. |
| AOUT | 14 / 19 | 17 / 19 | The 2021 10-K explicitly reports no borrowings under its revolving credit facility and no preferred shares issued or outstanding. |
| GIFT | 0 / 19 | 16 / 19 | 2021 audited Form 1-K is a Regulation A filing; financial statements are in a separate HTML exhibit, not Company Facts. |
| GROV | 11 / 19 | 17 / 19 | 2021 audited Legacy Grove statements are in the S-4/A filed April 18, 2022; the automatic scan selected the SPAC-era 10-K context rather than the operating predecessor's statements. |
| HVT | 13 / 19 | 17 / 19 | The 2021 10-K reports EBIT as “income before interest and income taxes,” explicitly says there was no funded debt, and states no preferred stock was issued. Two groups remain not separately reported. |
| BURL | 13 / 19 | 17 / 19 | The 2021 10-K supports a company-defined gross-profit calculation, a clearly labelled operating-income proxy, derived total liabilities, and zero preferred stock. Two groups remain not separately reported. |
| CATO | 14 / 19 | 18 / 19 | The 2021 10-K supports gross-margin dollars, zero funded debt, and derived total liabilities. Minority interest is not separately reported. |
| DG | 14 / 19 | 16 / 19 | The 2021 10-K explicitly reports zero preferred stock and supports derived total liabilities. Current debt is not separately available on a carrying-value basis; short-term investments and minority interest are not separately reported. |
| BBW | 14 / 19 | 18 / 19 | The 2021 10-K supports a derived operating-income proxy, explicit zero funded debt, and derived total liabilities. Minority interest is not separately reported. |
| FLXS | 14 / 19 | 16 / 19 | The 2021 10-K reports a $3.5 million line of credit within long-term liabilities and no current funded debt. Short-term investments, minority interest and preferred stock remain not separately reported. |
| FIGS | 14 / 19 | 17 / 19 | The 2021 10-K explicitly supports zero funded debt and zero preferred stock. Short-term investments and minority interest are not separately reported. |
| RVLV | 14 / 19 (2022 snapshot) | 16 / 19 | The 2021 10-K explicitly reports no outstanding line-of-credit borrowings. Short-term investments, minority interest and preferred stock are not separately quantified. |
| SGU | 13 / 19 | 14 / 19 | The 2021 10-K supports derived total liabilities from total assets less total partners’ capital. Partnership capital is not treated as shareholder equity or retained earnings. |
| ROST | 14 / 19 | Filing-level review | The 2021 10-K supports gross profit, operating income, zero current funded debt, long-term debt, zero preferred stock, and derived total liabilities. Short-term investments and minority interest are not separately available. |
| BARK | 14 / 19 | Filing-level review | The fiscal-2022 10-K supports the reviewed operating, cash-flow, balance-sheet, debt, PPE, and preferred-stock facts; cash capex is distinguished from non-cash PPE additions. |
| CPNG | 14 / 19 | Filing-level review | The 2021 10-K supports current and long-term funded debt, preferred units, and the operating/cash-flow/balance-sheet facts; gross profit is derived from revenue less cost of sales. |
| PTON | 14 / 19 | Filing-level review | The fiscal-2021 10-K supports marketable securities, convertible notes, preferred-stock conversion, and the cash-versus-accrued PPE capex distinction. |
| TGT | Not separately stated | Filing-level review | The eligible 2021 10-K reports $4.985 billion of short-term investments, $171 million of current debt, $13.549 billion of long-term debt, and no preferred stock outstanding. Current and long-term debt include finance leases; operating leases are excluded. |

RENT's $3.5 million current debt is the separately disclosed short-term financing included in accrued expenses; its preferred-stock zero reflects that the IPO converted all outstanding redeemable preferred shares into common stock and none remained outstanding at January 31, 2022. AOUT's current and long-term funded-debt zeroes are supported by the explicit no-borrowings disclosure and the absence of other funded-debt lines on its balance sheet; preferred stock is explicitly none issued or outstanding. Current and noncurrent operating lease liabilities are excluded from funded debt. Short-term investments and minority interest remain blank because they are not separately reported.

Values entered in `GIFT_GROV_MANUAL_FACTS.csv` are reported values or explicitly labelled calculations/proxies. GIFT's debt fields are transparent sums of separately reported note lines; its gross profit is revenue less cost of revenue. HVT's EBIT proxy is the reported “income before interest and income taxes” line, and its debt/preferred-stock zeroes are explicit. BURL's gross profit follows the company's stated definition; its operating-income proxy is medium confidence because it is derived rather than reported. CATO's gross-profit calculation follows the company's retail-sales-less-cost-of-goods-sold definition, and the filing explicitly states there were no credit-facility borrowings. BBW's operating-income proxy is medium confidence; its zero funded debt is explicit. DG's current debt remains blank because a current carrying-value split is not separately reported. FLXS's $3.5 million line of credit is reported within long-term liabilities. Derived total-liability amounts are reconciled to the balance-sheet totals and include lease liabilities. Blank fields remain blank where a separate value is not disclosed.

## GIFT — Giftify, formerly RDE, ticker RSTN

The SEC filing index shows that RDE filed its 2021 Form 1-K on March 11, 2022. The filing includes audited consolidated financial statements for 2021 and 2020. The primary filing document is a short Form 1-K cover; the actual financial statements are in `part-ll.htm`. This explains why the automated primary-document/Company Facts check returned no candidate facts even though the financial statements are available.

Manually reviewed facts recovered **16 of 19** candidate groups for fiscal 2021:

- Income statement: net loss, revenue, operating loss; gross profit calculated as revenue less cost of revenues.
- Cash flow: net cash used in operating activities and zero cash capex. The later 2022 Form 10-K explicitly states there were no investing activities in 2021.
- Balance sheet: current assets, current liabilities, cash, total assets, accumulated deficit, total stockholders' deficiency, preferred stock (explicitly none outstanding), and total liabilities.
- Debt: current and noncurrent amounts derived from the specific note-payable lines.

Not separately disclosed as a distinct line: short-term investments, minority interest and net PPE. These remain blank. The strict current-debt figure excludes the separately labelled acquisition obligation; an alternative debt-like total including that $77,092 obligation is included as a separate row in the facts CSV. Lease liabilities are excluded from both debt fields. Those definitions should be reviewed against the app's factor conventions before any production use.

### GIFT price history

FinanceCharts labels its first price column **Adjusted Close**. Its weekly historical table shows **$0.90 on July 1, 2022** with reported volume of 400. Because the available observation is weekly rather than a verifiable daily series, it remains a candidate only and is not an automatic replacement for a daily adjusted-close endpoint.

The same source shows weekly adjusted-close observations of $3.12 on July 7, 2023 and $4.20 on July 5, 2024, both with zero reported volume. Those observations are **not accepted as verified daily endpoints**. We leave those endpoints unresolved rather than manufacture daily prices from weekly, zero-volume quotes.

The refreshed audit (run `48256163493`) confirms that Yahoo's current `GIFT` symbol returns both required adjusted-close endpoints for all four snapshots, including the 2022 and 2023 historical periods. The audit now queries `GIFT` across the full historical range first and tries `RSTN` only as a fallback. All eight GIFT endpoint observations in the refreshed output use `GIFT`; the old `RSTN` query still returns HTTP 404 but does not create a coverage gap.

Giftify's 2024 Form 10-K confirms the symbol change from RSTN to GIFT became effective **October 28, 2024**. The earlier script mapping had incorrectly moved the symbol on September 4, 2024 (the board approval date). The research script and tests have been corrected to use October 28, 2024.

## HVT — Haverty Furniture Companies

Haverty's 2021 Form 10-K was filed March 1, 2022, before the July 1, 2022 snapshot. The audited consolidated statements are presented in thousands; values below are converted to USD dollars.

Manual review raises candidate-group coverage from **13 of 19 to 17 of 19**:

- **Operating income / EBIT proxy:** $118.304 million, reported as “income before interest and income taxes.” This is a clearly labelled proxy rather than a line item literally called operating income.
- **Current debt:** $0 and **long-term debt:** $0. The filing explicitly states that there were no short-term borrowings or funded debt and no outstanding borrowings under its revolving credit agreement at year-end. Current and noncurrent operating lease liabilities remain excluded from debt, consistent with the treatment used in the GIFT/GROV review.
- **Preferred stock:** $0; the balance sheet says none was issued.
- **Short-term investments:** not separately reported; the current-asset listing has no separate line. Leave blank rather than infer zero.
- **Minority interest:** not separately reported as a separate balance-sheet line. Leave blank rather than infer zero.

The 2021 balance sheet and income statement are in the SEC-filed 10-K. The filing's contractual-obligations discussion and credit-arrangement note support the zero-debt treatment.

## BURL — Burlington Stores

Burlington's audited 2021 Form 10-K was filed March 16, 2022, before the July 1, 2022 snapshot. The statements present amounts in thousands; the manual facts CSV converts them to USD dollars. Manual review raises candidate-group coverage from **13 of 19 to 17 of 19**.

Recovered groups:

- **Gross profit:** $3.870394 billion, calculated using the company's stated definition of gross margin as net sales less cost of sales ($9.306549 billion less $5.436155 billion). This is the company's gross-margin basis; other revenue is separately reported.
- **Operating income proxy:** $760.609 million, derived as total revenue less cost of sales, SG&A, depreciation and amortization, and impairment charges. The filing does not report a distinct operating-income subtotal; non-operating other income and debt-related costs are excluded. This is labelled a medium-confidence proxy, not a reported GAAP line item.
- **Total liabilities:** $6.329096 billion, derived as total assets of $7.089513 billion less stockholders' equity of $760.417 million. This includes operating lease liabilities and is not a funded-debt figure.
- **Preferred stock:** $0; the balance sheet and capital-stock note explicitly state that no preferred shares were issued or outstanding.

Short-term investments and minority interest are not separately reported and remain blank. In particular, the broad “prepaid and other current assets” line is not treated as evidence of zero short-term investments.

## BBW — Build-A-Bear Workshop

Build-A-Bear's audited 2021 Form 10-K was filed April 14, 2022, before the July 1, 2022 snapshot. The financial statements present amounts in thousands; the manual facts CSV converts them to USD dollars. Manual review raises candidate-group coverage from **14 of 19 to 18 of 19**.

Recovered groups:

- **Operating income proxy:** $50.705 million, derived as consolidated gross profit of $217.955 million less SG&A of $167.250 million. The reported pretax income is $50.710 million after $5 thousand of net interest income; the filing does not present a separate operating-income subtotal. The proxy is labelled medium confidence.
- **Current debt:** $0 and **long-term debt:** $0. The filing explicitly states that no borrowings were outstanding under its credit agreement at January 29, 2022. Current and noncurrent operating lease liabilities are excluded from debt.
- **Total liabilities:** $172.641 million, derived as total assets of $266.324 million less stockholders' equity of $93.683 million. This reconciles to the reported liability lines and includes operating lease liabilities.

Minority interest is not separately reported and remains blank. Preferred stock is explicitly zero in the balance sheet, and the automated scan already detected that group.

## CATO — The Cato Corporation

Cato's audited 2021 Form 10-K was filed March 23, 2022, before the July 1, 2022 snapshot. The financial statements present amounts in thousands; the manual facts CSV converts them to USD dollars. Manual review raises candidate-group coverage from **14 of 19 to 18 of 19**.

Recovered groups:

- **Gross profit:** $308.293 million, calculated as retail sales of $761.358 million less cost of goods sold of $453.065 million. The filing's MD&A describes gross-margin dollars as retail sales less cost of goods sold, excluding depreciation. Other revenue is separately presented and is not included in this gross-profit calculation.
- **Current debt:** $0 and **long-term debt:** $0. The filing explicitly says there were no borrowings outstanding under the credit facility at January 29, 2022, and the balance sheet has no separate funded-debt line. Current and noncurrent lease liabilities are excluded from debt.
- **Total liabilities:** $379.570 million, derived as total assets of $633.766 million less total stockholders' equity of $254.196 million. This reconciles to the reported current and noncurrent liabilities and includes lease liabilities.

Minority interest is not separately reported in the equity presentation and remains blank. The filing reports short-term investments, preferred stock and the other already detected groups, so no manual override is needed for those fields.

## FLXS — Flexsteel Industries

Flexsteel's audited 2021 Form 10-K was filed September 8, 2021, before the July 1, 2022 snapshot. The balance sheet is dated June 30, 2021 and presents amounts in thousands. Manual review raises candidate-group coverage from **14 of 19 to 16 of 19**.

Recovered groups:

- **Current debt:** $0. The balance sheet has no current funded-debt line; it separately presents the only line of credit in long-term liabilities. Current operating lease liabilities are excluded.
- **Long-term debt:** $3.5 million, the line-of-credit balance reported within long-term liabilities. The facility's August 28, 2022 maturity was more than one year after the June 30, 2021 balance-sheet date, consistent with its long-term classification.

Short-term investments, minority interest and preferred stock are not separately reported and remain blank. The broad “Other” current-asset line is not assumed to be short-term investments, and no preferred-stock zero is inferred from the absence of a separate line.

## DG — Dollar General

Dollar General's audited 2021 Form 10-K was filed March 18, 2022, before the July 1, 2022 snapshot. The financial statements present amounts in thousands; the manual facts CSV converts them to USD dollars. Manual review raises candidate-group coverage from **14 of 19 to 16 of 19**.

Recovered groups:

- **Preferred stock:** $0; the consolidated balance sheet presents the preferred-stock balance as a dash.
- **Total liabilities:** $20.065385 billion, derived as total assets of $26.327371 billion less shareholders' equity of $6.261986 billion. This includes operating lease liabilities and funded debt.

The following fields remain blank rather than being guessed:

- **Short-term investments:** no separate current-asset line. The filing says cash equivalents include highly liquid investments with original maturities of three months or less; these are not reclassified as separate short-term investments.
- **Minority interest:** no separate noncontrolling-interest line in the equity presentation.
- **Current debt:** the balance sheet reports current and long-term obligations in a combined long-term-obligations line, without a separate current carrying-value amount. The contractual maturity schedule reports principal due within one year, but that face-value schedule is not substituted for a current carrying-value balance.

## GROV — Grove Collaborative

The SEC filing index confirms that Grove's S-4/A containing audited Legacy Grove financial statements was filed **April 18, 2022**, before the July 1, 2022 snapshot. The 2022 Form 10-K later confirms that the June 2022 transaction was accounted for as a reverse recapitalization, with Legacy Grove as the accounting acquirer, and that historical financial information represents Legacy Grove's accounts. This is the correct predecessor basis for the July 2022 historical snapshot.

Manually reviewed facts recover **17 of 19** candidate groups for fiscal 2021. All six duration groups are present. Balance-sheet coverage is present except short-term investments and minority interest, which are not separately reported. The filing presents amounts in thousands; the CSV converts all values to USD dollars. Current and noncurrent debt exclude operating lease liabilities and follow the filing's separate debt lines.

## ROST — Ross Stores

Ross Stores' audited fiscal-2021 Form 10-K (year ended January 29, 2022) was filed March 29, 2022, before the July 1, 2022 snapshot. The statements present amounts in thousands; the manual facts CSV converts them to USD dollars.

Reviewed and recorded values:

- **Gross profit:** $5.207337 billion, derived as sales of $18.916244 billion less cost of goods sold of $13.708907 billion.
- **Operating income:** $2.332868 billion, derived as sales less cost of goods sold and SG&A of $2.874469 billion. Net interest expense is excluded; the statement presents earnings before taxes after interest rather than a separate operating-income subtotal.
- **Current debt:** $0. The balance sheet shows no current portion of long-term debt and the filing says there were no revolving-credit borrowings outstanding at year-end. Current operating lease liabilities are excluded.
- **Long-term debt:** $2.452325 billion, reported separately from noncurrent operating lease liabilities.
- **Preferred stock:** $0; the filing explicitly states that no preferred stock is issued or outstanding.
- **Total liabilities:** $9.580206 billion, derived as total assets of $13.640256 billion less stockholders' equity of $4.060050 billion. This includes operating lease liabilities.

Short-term investments remain blank: the balance sheet has no distinct current short-term-investments line, and the collateral-trust disclosure combines restricted cash, cash equivalents and investments without separately quantifying a current short-term investment amount. Minority interest is not separately reported; the filing says the consolidated subsidiaries are wholly owned. Neither field is assumed to be zero.

Source: [Ross Stores fiscal-2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/745732/000074573222000014/rost-20220129.htm), filed March 29, 2022; balance sheet and statements on pp. 37–40, preferred-stock note, and credit-facility disclosure.

## SGU — Star Group, L.P.

Star Group's audited 2021 Form 10-K was filed December 9, 2021, before the July 1, 2022 snapshot. The statements present amounts in thousands. Manual review adds one candidate group, raising coverage from **13 of 19 to 14 of 19**.

- **Total liabilities:** $575.659 million, derived as total assets of $853.863 million less total partners' capital of $278.204 million. This reconciles to the balance-sheet liabilities and includes operating lease liabilities.

Star Group is a limited partnership. Its partners' capital is not relabelled as corporate shareholder equity or retained earnings. The filing does not separately report short-term investments or minority interest; preferred stock and retained earnings are not treated as applicable corporate-equity fields. Those groups remain blank rather than being inferred as zero.

Source: [Star Group 2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/1002590/000156459021059752/sgu-10k_20210930.htm), F-4, consolidated balance sheets.

## FIGS — FIGS, Inc.

FIGS' audited 2021 Form 10-K was filed March 10, 2022, before the July 1, 2022 snapshot. Its statements are presented in thousands; the manual facts CSV records explicit debt and preferred-stock findings in USD and documents the two remaining fields as not separately reported. Manual review raises the candidate-group assessment from **14 of 19 to 17 of 19**.

- **Current debt:** $0 and **long-term debt:** $0. The company terminated its prior revolving facility in September 2021 and reported no outstanding borrowings under its new $100 million facility at December 31, 2021. Outstanding letters of credit were not funded borrowings and were secured by cash collateral. Deferred rent and lease-incentive liabilities are not reclassified as funded debt.
- **Preferred stock:** $0; the balance sheet explicitly reports zero preferred shares issued and outstanding.
- **Short-term investments:** not separately reported. The filing says money-market holdings are cash equivalents because their original maturities are three months or less; they are not reclassified as short-term investments.
- **Minority interest:** not separately reported as a distinct balance-sheet line. Leave blank rather than infer zero.

Source: [FIGS 2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/1846576/000095017022003380/figs-20211231.htm), filed March 10, 2022; audited balance sheet pp. 67, statements of operations p. 68, cash flow statement p. 70, and revolving-credit-facility note.

## RVLV — Revolve Group, Inc.

Revolve's audited 2021 Form 10-K was filed February 28, 2022, before the July 1, 2022 snapshot. The statements are presented in thousands. Manual review confirms two additional candidate groups, raising the July 2022 assessment from **14 of 19 to 16 of 19**.

- **Current funded debt:** $0 and **long-term funded debt:** $0. The company explicitly states that no borrowings were outstanding under its $75 million revolving line of credit at December 31, 2021. Current and non-current lease liabilities are separately presented and excluded from funded debt.
- **Short-term investments:** not separately reported. The filing says money-market funds are included in cash equivalents because highly liquid investments with original maturities of three months or less are treated as cash equivalents.
- **Minority interest:** not separately reported as a distinct balance-sheet line. Leave blank rather than infer zero.
- **Preferred stock:** no balance-sheet amount is separately presented. The filing notes that the charter authorizes blank-check preferred stock, but authorization alone does not establish whether shares were issued; leave blank rather than infer zero.

Source: [Revolve Group 2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/1746618/000095017022002309/rvlv-20211231.htm), audited balance sheet p. 82 and Note 6, line-of-credit disclosure.

## Price-data conclusion

The alias correction has now been tested in the refreshed automated audit. Yahoo's current `GIFT` symbol supplies all four start and anniversary endpoint pairs; no weekly FinanceCharts observation is used to fill a daily endpoint. The RSTN fallback remains documented because the old symbol's endpoint returns HTTP 404. The weekly FinanceCharts observations remain candidate-only/rejected as daily observations and are not part of the successful coverage result.

## Files

- `GIFT_GROV_MANUAL_FACTS.csv` — manually transcribed and derived 2021 facts with source URL, statement location, treatment and confidence.
- `GIFT_PRICE_OBSERVATIONS.csv` — historical vendor observations and limitations.
- `GIFT_GROV_MANUAL_REVIEW.md` — this methodology and conclusion.

## Primary sources

- [RDE 2021 Form 1-K filing index (filed March 11, 2022)](https://www.sec.gov/Archives/edgar/data/1760233/000149315222006646/0001493152-22-006646-index.html)
- [RDE 2021 Form 1-K financial statements](https://www.sec.gov/Archives/edgar/data/1760233/000149315222006646/part-ll.htm)
- [RDE 2022 Form 10-K — comparative 2021 cash flow, balance sheet and investing-activity confirmation](https://www.sec.gov/Archives/edgar/data/1760233/000149315223006895/form10-k.htm)
- [Grove S-4/A filing index (filed April 18, 2022)](https://www.sec.gov/Archives/edgar/data/1841761/000119312522107407/0001193125-22-107407-index.htm)
- [Grove audited Legacy Grove financial statements in S-4/A](https://www.sec.gov/Archives/edgar/data/1841761/000119312522107407/d272389ds4a.htm)
- [Grove 2022 Form 10-K — reverse recapitalization and accounting predecessor](https://www.sec.gov/Archives/edgar/data/1841761/000184176123000012/grov-20221231.htm)
- [Haverty Furniture 2021 Form 10-K — audited financial statements and debt disclosures](https://www.sec.gov/Archives/edgar/data/216085/000114036122007311/hvt10k123121.htm)
- [Burlington Stores 2021 Form 10-K — audited financial statements](https://www.sec.gov/Archives/edgar/data/1579298/000095017022003963/burl-20220129.htm)
- [The Cato Corporation 2021 Form 10-K — audited financial statements and credit-facility disclosure](https://www.sec.gov/Archives/edgar/data/18255/000001825522000011/cato20210130.htm)
- [Dollar General 2021 Form 10-K — audited financial statements and debt maturity disclosures](https://www.sec.gov/Archives/edgar/data/29534/000155837022003921/dg-20220128x10k.htm)
- [Build-A-Bear Workshop 2021 Form 10-K — audited financial statements and credit-facility disclosure](https://www.sec.gov/Archives/edgar/data/1113809/000143774922008972/bbw20220129_10k.htm)
- [Flexsteel Industries 2021 Form 10-K — audited financial statements and credit agreement](https://www.sec.gov/Archives/edgar/data/37472/000003747221000023/flxs-20210630x10k.htm)
- [Giftify 2024 Form 10-K — ticker change effective October 28, 2024](https://www.sec.gov/Archives/edgar/data/1760233/000164117225001500/form10-k.htm)
- [FinanceCharts GIFT historical price page](https://www.financecharts.com/stocks/GIFT/summary/price)


## AOUT — American Outdoor Brands

American Outdoor Brands' fiscal-2021 Form 10-K covers the year ended April 30, 2021 and was filed before the July 1, 2022 snapshot. The statements present amounts in thousands. Manual review raises candidate-group coverage from **14 of 19 to 17 of 19**:

- **Current funded debt:** $0 and **long-term funded debt:** $0. The filing explicitly states that no borrowings were outstanding under its $50 million revolving credit facility at April 30, 2021. The balance sheet contains no other funded-debt line. Current and noncurrent operating lease liabilities are excluded from funded debt.
- **Preferred stock:** $0; the balance sheet explicitly states that no shares were issued or outstanding.
- **Short-term investments:** not separately reported. The broad prepaid/other-current-assets line is not treated as proof of zero investments.
- **Minority interest:** not separately reported as a separate balance-sheet line; left blank.

The filing reports the line-of-credit availability and zero outstanding borrowings in the liquidity discussion and repeats the no-borrowings status in its market-risk disclosure. The audited balance sheet separately identifies lease liabilities and explicitly identifies the preferred-stock status.


## RENT — Rent the Runway

Rent the Runway's fiscal-2021 Form 10-K (year ended January 31, 2022) was filed April 14, 2022, before the July 1, 2022 snapshot. The audited financial statements report amounts in millions. Manual review adds a clearly identified current-debt value and confirms preferred stock is zero:

- **Current debt:** $3.5 million. Note 9 separately lists $3.5 million of short-term financing within accrued expenses and other current liabilities. This is included as current funded debt rather than being hidden inside the general accrued-liability total. Operating lease liabilities are excluded.
- **Preferred stock:** $0. No preferred shares were issued or outstanding at January 31, 2022. The IPO converted the previously outstanding redeemable preferred shares into Class A common shares.

The filing also states that none of the $260.8 million of debt was payable within the next 12 months; the balance sheet and debt note present the $260.8 million as noncurrent debt. Short-term investments and minority interest remain blank where no separate value is reported.

## BARK — BARK, Inc.

BARK's fiscal-2022 Form 10-K covers the year ended March 31, 2022 and was filed May 31, 2022, before the July 1, 2022 snapshot. The audited statements are presented in thousands; the manual facts file converts them to USD. The company completed its business combination in June 2021, and the filing explains that Legacy BARK was the accounting acquirer, so the audited historical statements reflect Legacy BARK's operations.

- **Operating performance:** revenue $507.406 million, gross profit $282.106 million, operating loss $94.181 million, and net loss $68.299 million.
- **Cash flow and investment:** operating cash flow was negative $172.338 million; cash capital expenditures were negative $21.172 million. The cash-flow statement separately discloses $0.339 million of PPE purchases included in accounts payable/accruals, so capex is recorded as cash outflow only and does not claim to capture non-cash additions.
- **Balance sheet:** current assets $368.142 million, current liabilities $108.611 million, total assets $434.061 million, cash and cash equivalents $199.397 million, net PPE $28.128 million, total liabilities $217.000 million, and stockholders' equity $217.061 million. Total liabilities and current liabilities include lease liabilities as reported.
- **Debt:** long-term debt is $76.190 million net of deferred financing fees and debt discount. The filing reports no current funded-debt line; the Western Alliance facility had no borrowings at year-end. Operating lease liabilities are excluded from funded debt.
- **Preferred stock:** $0; no redeemable convertible preferred shares were authorized or outstanding at March 31, 2022 after conversion to common stock.
- **Retained earnings:** accumulated deficit of $248.253 million is retained as a clearly labelled proxy, not relabelled as a positive retained-earnings balance.
- **Short-term investments and minority interest:** not separately reported; left blank rather than inferred to be zero.

Source: [BARK fiscal-2022 Form 10-K](https://www.sec.gov/Archives/edgar/data/1819574/000181957422000049/bark-20220331.htm), filed May 31, 2022; audited balance sheet F-6, operations F-7, cash flows F-9, debt note F-24–F-25, and preferred-stock note F-27.

## CPNG — Coupang, Inc.

Coupang's 2021 Form 10-K was filed before the July 1, 2022 snapshot and contains audited consolidated financial statements for the year ended December 31, 2021. Statements are presented in thousands of U.S. dollars; the facts file converts them to USD.

- **Operating performance:** revenue $18.406 billion, gross profit derived at $2.951 billion (revenue less cost of sales; no separate gross-profit subtotal), operating loss $1.494 billion, and net loss $1.543 billion.
- **Cash flow and investment:** operating cash flow was negative $410.578 million; purchases of property and equipment were negative $673.663 million. Capex records the cash purchase line, not net investing cash flow.
- **Balance sheet:** current assets $5.637 billion, current liabilities $4.744 billion, total assets $8.642 billion, cash and cash equivalents $3.488 billion, net PPE $1.348 billion, total liabilities $6.466 billion, and stockholders'/members' equity $2.176 billion. Reported current and total liabilities include lease obligations.
- **Debt:** current debt is $349.528 million, comprising $7.811 million of short-term borrowings plus $341.717 million current portion of long-term debt. Long-term debt is $283.190 million. Operating lease obligations and defined severance benefits are excluded from funded debt.
- **Preferred stock:** $0; no redeemable convertible preferred units were authorized, issued, or outstanding at December 31, 2021.
- **Retained earnings:** accumulated deficit of $5.651 billion is used as a clearly labelled retained-earnings proxy.
- **Short-term investments and minority interest:** not separately reported; left blank. Cash equivalents are not reclassified as short-term investments.

Source: [Coupang 2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/1834584/000183458422000015/cpng-20211231.htm), audited balance sheet p. 70, operations p. 71, and cash flows p. 74.

## PTON — Peloton Interactive, Inc.

Peloton's fiscal-2021 Form 10-K was filed August 27, 2021, well before the July 1, 2022 snapshot. It reports audited statements for the year ended June 30, 2021. Amounts are presented in millions of U.S. dollars; the facts file converts them to USD.

- **Operating performance:** revenue $4.0218 billion, gross profit $1.452 billion, operating loss $187.8 million, and net loss $189.0 million.
- **Cash flow and investment:** operating cash flow was negative $239.7 million; cash purchases of property and equipment were negative $241.0 million. The filing separately reports $46.1 million of property and equipment accrued but unpaid, so the capex field is explicitly cash purchases only.
- **Balance sheet:** current assets $2.8181 billion, current liabilities $1.243 billion, total assets $4.4856 billion, cash and cash equivalents $1.1348 billion, current marketable securities $472.0 million, net PPE $591.9 million, total liabilities $2.7315 billion, and stockholders' equity $1.7541 billion. Reported liabilities include operating lease obligations.
- **Debt:** current funded debt is recorded as $0 because no current funded-debt line is presented; current operating lease liabilities are excluded. Long-term debt is $829.8 million, the net carrying amount of convertible senior notes. The filing also reports $0.8 million of finance-lease principal repayments during the year; this is not treated as a balance-sheet current funded-debt balance.
- **Preferred stock:** $0 at June 30, 2021. All redeemable convertible preferred stock had converted to common stock in the fiscal-2020 IPO.
- **Retained earnings:** accumulated deficit of $883.0 million is used as a clearly labelled proxy.
- **Minority interest:** no separate balance-sheet amount is reported; left blank.

Source: [Peloton fiscal-2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/1639825/000163982521000256/pton-20210630.htm), filed August 27, 2021; audited balance sheet p. 69, operations and cash flows p. 70, equity roll-forward p. 71, and debt/investment notes.


## TGT — Target Corporation

Target's fiscal-2021 Form 10-K covers the year ended January 29, 2022 and was filed March 9, 2022, before the July 1, 2022 snapshot. The audited statements present amounts in millions of U.S. dollars; the manual facts file converts them to USD.

- **Operating performance:** total revenue $106.005 billion, operating income $8.946 billion, and net earnings $6.946 billion. Gross profit is derived as sales of $104.611 billion less cost of sales of $74.963 billion ($29.648 billion). This follows Target's stated gross-margin-on-sales basis and excludes other revenue from the gross-profit calculation.
- **Cash flow and investment:** operating cash flow was $8.625 billion; cash expenditures for property and equipment were $3.544 billion (recorded as a negative cash outflow).
- **Balance sheet:** current assets $21.573 billion, current liabilities $21.747 billion, total assets $53.811 billion, cash and cash equivalents $5.911 billion, net PPE $28.181 billion, retained earnings $6.920 billion, shareholders' investment $12.827 billion, and derived total liabilities $40.984 billion. The cash-and-equivalents line includes $4.985 billion of short-term investments and $577 million of card-settlement receivables; cash alone was $349 million.
- **Debt:** current debt is $171 million and long-term debt is $13.549 billion. These balance-sheet debt-and-borrowings lines include finance-lease liabilities ($108 million current and $1.967 billion noncurrent); operating lease liabilities are excluded from funded debt. The company reports no balances under its revolving credit facilities during 2021.
- **Preferred stock:** $0; the balance-sheet footnote explicitly states that no preferred shares were issued or outstanding.
- **Minority interest:** no separate noncontrolling-interest balance is presented; left blank rather than assumed zero.

Source: [Target fiscal-2021 Form 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741922000007/tgt-20220129.htm), filed March 9, 2022; audited statements pp. 38–41, short-term investments Note 2, and debt Note 16.


## WMT — Walmart Inc.

Walmart's fiscal-2022 Form 10-K covers the year ended January 31, 2022 and was filed March 18, 2022, before the July 1, 2022 snapshot. The audited statements present amounts in millions of U.S. dollars; the manual facts file converts them to USD.

- **Operating performance:** total revenue $572.754 billion, operating income $25.942 billion, and net income attributable to Walmart $13.673 billion. Gross profit is derived as net sales of $567.762 billion less cost of sales of $429.000 billion ($138.762 billion). Walmart notes that some distribution and occupancy costs are classified in operating expenses, so this gross-profit measure may not be directly comparable with retailers using different classifications.
- **Cash flow and investment:** operating cash flow was $24.181 billion; cash payments for property and equipment were $13.106 billion (recorded as a negative cash outflow).
- **Balance sheet:** current assets $81.070 billion, current liabilities $87.379 billion, total assets $244.860 billion, cash and cash equivalents $14.760 billion, net PPE $94.515 billion, retained earnings $86.904 billion, total equity $91.891 billion, and derived total liabilities $152.969 billion. Noncontrolling interest is separately reported at $8.638 billion. No separate short-term-investments or preferred-stock balance is presented; those fields remain blank.
- **Debt:** current funded debt is $3.724 billion, comprising $410 million short-term borrowings, $2.803 billion long-term debt due within one year, and $511 million current finance-lease obligations. Long-term debt is $39.107 billion, comprising $34.864 billion long-term debt and $4.243 billion long-term finance-lease obligations. Operating lease obligations ($1.483 billion current and $13.009 billion long-term) are excluded from funded debt. Total liabilities includes both operating and finance lease liabilities.

Source: [Walmart fiscal-2022 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416922000012/wmt-20220131.htm), filed March 18, 2022; audited statements pp. 53–57, MD&A debt rollforward, and Note 6.
