# Formula reconciliation checkpoint — historical backtest

**Branch:** `research/sec-pit-diagnostics`  
**Snapshot under study:** July 1, 2025  
**Status:** formula definitions recovered for most of the original metrics; historical input reconciliation is still incomplete. No strategy scores or new performance claims are approved by this note.

## Why this checkpoint exists

The first two-factor pilot uses manually verified SEC values for NWC / Total Assets and STA. Before expanding it, we recovered the original `financial_analysis.py` logic from the user's earlier project materials. That code makes clear that several candidate calculations in the Walmart reconstruction are not yet the same as the app's formulas.

The live `retail_company_scores.csv` is a current dataset, not a July 1, 2025 point-in-time dataset. Its Walmart row therefore cannot be used as a historical control observation. For example, its current NWC / Total Assets value is -7.9373%, while the manually verified July 1, 2025 snapshot value is -6.5661%. These are different reporting snapshots, not evidence that one calculation is wrong.

## Formula definitions recovered from the original project code

| Metric | Original project calculation | Historical backtest treatment |
|---|---|---|
| NWC / Total Assets | (Current Assets - Current Liabilities) / Total Assets | Reconstructed from the eligible 10-K; verified for all six pilot companies |
| STA | (Net Income - Operating Cash Flow) / Total Assets | Reconstructed from the eligible 10-K; verified for all six pilot companies |
| SNOA | ((Total Assets - Cash) - (Total Assets - short-term debt - long-term debt - minority interest - preferred stock - common equity)) / Total Assets | Must map each component to point-in-time SEC filing facts; preferred stock defaults to zero only if absent; minority interest cannot be silently assumed zero |
| CFOA | Sum of the four most recent annual Yahoo `Free Cash Flow` values / latest reported Total Assets | Historical reconstruction must use the same four-year FCF definition and the latest assets available at the snapshot |
| BM | Common Stock Equity / market capitalization | Requires point-in-time common equity, shares outstanding and market price |
| Earnings Yield | EBIT / Enterprise Value, where EV = market cap + total debt - (cash + current assets - current liabilities) + preferred stock + minority interest | Requires point-in-time market cap and all balance-sheet components; the cash adjustment is not simply cash |
| ROC | EBIT / (Net PPE + Net Working Capital) | Must use this exact denominator; the prior Walmart candidate using debt + equity - cash is not the app's ROC formula |
| Altman Z | 0.012 × WC/TA + 0.014 × retained earnings/TA + 0.033 × EBIT/TA + 0.006 × market cap/total liabilities + 0.999 × sales/TA | Requires all five components and point-in-time market cap |
| Gross Profitability (original short-term app) | (Total Revenue - Cost Of Revenue) / Total Assets | This is not the same as gross margin; not currently a category score in the live retail app |
| Margin Stability (MS) | Exact implementation not recovered from the source materials available in this checkpoint | Do not approve the provisional Walmart calculation yet |
| Margin Growth (MG) | Exact implementation not recovered from the source materials available in this checkpoint | Do not approve the provisional Walmart calculation yet |

## Walmart reconstruction: what needs correction or confirmation

The existing `WMT_2025_SNAPSHOT_FORMULA_AUDIT.md` contains useful point-in-time statement inputs, but some candidate formulas were explicitly provisional. In particular:

- **ROC:** replace the candidate denominator (debt + equity - cash) with the original app denominator, Net PPE + NWC, before treating it as an app-equivalent result.
- **Earnings Yield:** use the original EV construction above, including excess cash (cash + current assets - current liabilities), preferred stock and minority interest. Reconcile the Yahoo field mappings to SEC statement line items.
- **SNOA:** apply the exact operating-assets/operating-liabilities expression above. Reconcile short-term debt, long-term debt, minority interest, preferred stock and common equity to the filing; do not substitute a generic total-debt figure without checking its components.
- **CFOA:** the four-year FCF sum / latest total assets structure matches the original code, but confirm the annual FCF values and asset denominator are aligned to the July 1, 2025 information set.
- **BM:** use common stock equity / point-in-time market cap. The July 1 market cap must use a share count disclosed by that date and the snapshot price.
- **MS and MG:** keep the current Walmart candidates quarantined until the exact production formulas are found. In particular, do not silently equate gross margin (gross profit / sales) with gross profitability (gross profit / total assets).

## Scoring rules recovered from the live Store

- Risk weights: NWC / Total Assets 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%.
- Valuation weights: BM 50%, Earnings Yield 50%.
- Quality weights: ROC 40%, MS 30%, MG 30%.
- Higher-is-better: NWC / Total Assets, CFOA, Altman Z, BM, Earnings Yield, ROC, MS, MG.
- Lower-is-better: STA and SNOA.
- Percentile scores use average percentile ranks. Companies in peer categories with at least five members are ranked within their `Category_Universe`; smaller peer groups use the overall retail universe.
- Missing formulas are excluded and remaining weights renormalized. Risk, Valuation and Quality category scores are then equally weighted for Overall Score.

The July 2025 pilot's agreed research Risk variant excludes Altman Z. It must be labelled as a research variant, not a replay of the live Risk category.

## Next validation gate

1. Correct the Walmart ROC, Earnings Yield and SNOA reconstructions to the original definitions.
2. Recover the exact MS and MG definitions from the original retail scoring notebook or source.
3. Reconcile every required input to a filing accepted before the July 1, 2025 cutoff.
4. Only then expand the six-company historical factor table and compare complete category strategies with SPY.

Until these checks are complete, the existing two-factor result remains an exploratory demonstration only.
