# Formula reconciliation checkpoint — historical backtest

**Branch:** research/sec-pit-diagnostics  
**Snapshot under study:** July 1, 2025  
**Status:** original formulas recovered for the scoring metrics; historical input reconstruction remains incomplete. No strategy scores or new performance claims are approved by this note.

## Why this checkpoint exists

The first two-factor pilot uses manually verified SEC values for NWC / Total Assets and STA. Before expanding it, we recovered the original calculation logic from the user's earlier project materials. This prevents candidate calculations from being mistaken for the app's actual formulas.

The live retail_company_scores.csv is a current dataset, not a July 1, 2025 point-in-time dataset. Its Walmart row therefore cannot be used as a historical control observation. For example, its current NWC / Total Assets value is -7.9373%, while the manually verified July 1, 2025 snapshot value is -6.5661%. These are different reporting snapshots, not evidence that one calculation is wrong.

## Formula definitions recovered from original project code

| Metric | Original project calculation | Historical backtest treatment |
|---|---|---|
| NWC / Total Assets | (Current Assets - Current Liabilities) / Total Assets | Reconstructed from eligible 10-K; verified for all six pilot companies |
| STA | (Net Income - Operating Cash Flow) / Total Assets | Reconstructed from eligible 10-K; verified for all six pilot companies |
| SNOA | ((Total Assets - Cash) - (Total Assets - short-term debt - long-term debt - minority interest - preferred stock - common equity)) / Total Assets | Map each component to point-in-time filing facts; preferred stock defaults to zero only if absent; minority interest cannot be silently assumed zero |
| CFOA | Sum of four most recent annual Yahoo Free Cash Flow values / latest reported Total Assets | Historical reconstruction must use the same four-year FCF definition and latest assets available at snapshot |
| BM | Common Stock Equity / market capitalization | Requires point-in-time common equity, shares outstanding and market price |
| Earnings Yield | EBIT / EV, where EV = market cap + total debt - (cash + current assets - current liabilities) + preferred stock + minority interest | Requires point-in-time market cap and all balance-sheet components |
| ROC | EBIT / (Net PPE + Net Working Capital) | Use this exact denominator |
| Altman Z | 0.012 × WC/TA + 0.014 × retained earnings/TA + 0.033 × EBIT/TA + 0.006 × market cap/total liabilities + 0.999 × sales/TA | Requires all five components and point-in-time market cap |
| Gross Profitability (original short-term app) | (Total Revenue - Cost Of Revenue) / Total Assets | Not the same as gross margin; not currently a category score in the live retail app |
| MS | Mean of four annual (Yahoo Gross Profit / Yahoo Total Revenue) observations / sample standard deviation; pandas default ddof=1 | Exact notebook implementation recovered; four most recent common annual observations |
| MG | Geometric annual growth in Yahoo Gross Profit / Yahoo Total Revenue across four annual observations: product of newer/older adjacent-year margin ratios raised to 1/3, minus 1 | Exact notebook implementation recovered; three year-to-year intervals |

### Important implementation detail for MS and MG

The original notebook's calculate_ms(income, years=4) and calculate_mg(income, years=4) functions explicitly set years=4, intersect the Gross Profit and Total Revenue annual date indexes, and use the four most recent common observations in newest-to-oldest order.

- MS is arithmetic mean gross margin divided by sample standard deviation (Pandas default ddof=1).
- MG divides each newer-year gross margin by the next older-year gross margin, takes the geometric mean across the three adjacent-year ratios, and subtracts one.
- Do not substitute an eight-year academic-paper version.
- The code reads Yahoo's Gross Profit and Total Revenue rows. For the pilot reconstruction, Yahoo Gross Profit is mapped as Total Revenue minus Cost of Revenue, consistent with Yahoo's published annual financial statements. This can differ from an issuer's own separately reported gross-profit subtotal. Walmart is the clear example: SEC-reported Gross Profit is $162,785m, while Yahoo's Gross Profit field is $169,232m (= $680,985m Total Revenue - $511,753m Cost of Revenue).

## Walmart reconstruction

The Walmart audit now applies the exact original field mapping and records corrected results:

- NWC / Total Assets: -6.5661%.
- STA: -6.2441%.
- CFOA: 20.7625%.
- SNOA: 48.8649%.
- BM: 11.6089%.
- Earnings Yield: 3.5040%.
- ROC: 28.5300%.
- MS: 56.3597.
- MG: -0.3300%.

The four annual gross margins used for MS/MG (FY2025 to FY2022) are 24.8511%, 24.3754%, 24.1405%, and 25.0987%. These use Yahoo Gross Profit / Yahoo Total Revenue, where Yahoo Gross Profit is Total Revenue less Cost of Revenue. The earlier provisional calculation using the SEC-reported Gross Profit subtotal has been superseded.

## Six-company MS/MG reconstruction

A point-in-time annual gross-margin input file and summary table now cover WMT, TGT, HD, LOW, COST and AZO. Each company has four annual observations; every source filing date is on or before July 1, 2025. Costco and AutoZone use FY2024 as their latest available fiscal year because their next fiscal-year filings were not available at the snapshot. The file documents the SEC filing source for every annual observation.

These are reconstructed Yahoo-field-equivalent values, not archived yfinance downloads from July 2025. Yahoo's current annual financial statements were checked to confirm the Gross Profit / Total Revenue field mapping. Filing-based historical values remain subject to provider restatements and mapping differences.

## Scoring rules recovered from the live Store

- Risk weights: NWC / Total Assets 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%.
- Valuation weights: BM 50%, Earnings Yield 50%.
- Quality weights: ROC 40%, MS 30%, MG 30%.
- Higher-is-better: NWC / Total Assets, CFOA, Altman Z, BM, Earnings Yield, ROC, MS, MG.
- Lower-is-better: STA and SNOA.
- Percentile scores use average percentile ranks. Companies in peer categories with at least five members are ranked within their Category_Universe; smaller peer groups use the overall retail universe.
- Missing formulas are excluded and remaining weights renormalized. Risk, Valuation and Quality category scores are then equally weighted for Overall Score.

The July 2025 pilot's agreed research Risk variant excludes Altman Z. It must be labelled as a research variant, not a replay of the live Risk category.

## Next validation gate

1. Reconcile historical EBIT, minority-interest, debt and invested-capital fields before claiming full Valuation/Quality category reconstruction.
2. Continue the six-company point-in-time reconstruction for remaining factors.
3. Keep unavailable or mismatched inputs explicit; do not silently substitute similar-looking statement subtotals.
4. Only then calculate peer percentiles/category scores and compare category strategies with SPY.

The existing two-factor result remains an exploratory demonstration only.
