# July 1, 2025 six-company factor-input coverage

This is a transparent coverage checkpoint, not a scorecard. A status of `reconstructed` means a formula value has been assembled from historical inputs; it does not automatically mean every provider mapping has passed parity review. `Reconstructed proxy` specifically means the filing inputs are assembled but the historical Yahoo field mapping is not yet approved.

| Factor | WMT | TGT | HD | LOW | COST | AZO |
|---|---|---|---|---|---|---|
| NWC / Total Assets | Verified | Verified | Verified | Verified | Verified | Verified |
| STA | Verified | Verified | Verified | Verified | Verified | Verified |
| SNOA | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| CFOA | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| Altman Z | Pending | Not yet | Not yet | Not yet | Not yet | Not yet |
| Book-to-Market | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| Earnings Yield | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed |
| ROC | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed | Proxy reconstructed |
| MS | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| MG | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |

## Interpretation

- NWC / Total Assets and STA are the only Risk inputs currently verified across all six companies.
- SNOA and CFOA are reconstructed for all six companies. SNOA uses annual balance-sheet values for cash, financing debt, noncontrolling interest, preferred stock and common equity. Negative common equity at Lowe's and AutoZone is retained. CFOA uses four annual free-cash-flow observations divided by latest annual Total Assets. Both are filing-based reconstructions rather than archived Yahoo observations.
- Book-to-Market is reconstructed for all six companies using common equity from the eligible annual 10-K, the July 1, 2025 raw closing price, and the latest shares-outstanding disclosure available before the snapshot. Share counts are not exact July 1 registers; the dates and sources are recorded in the BM input file.
- Earnings Yield and ROC are now filing-reconstructed for all six companies. Enterprise Value uses the original cash + current assets - current liabilities adjustment; ROC uses Net PPE + NWC. EBIT mapping is not uniform across issuers, and the historical Yahoo EBIT field has not been independently captured, so both remain **proxy reconstructed**, not final provider-parity values.
- Altman Z has not yet been reconstructed for the six-company snapshot.
- MS and MG are reconstructed for all six companies from four annual gross-margin observations using the original Yahoo field mapping. These are filing-based reconstructions, not archived Yahoo downloads from the snapshot date.

## Important consequence

**Do not calculate or present full Risk, Valuation, Quality or Overall strategy scores yet.** The required inputs are not complete across the six companies, and some reconstructed inputs still have explicit provider-mapping limitations. The two-factor Risk pilot remains the only cross-company strategy demonstration currently available, and it is a reduced research variant rather than the live Risk category.

## Reconstruction artifacts

- CFOA: [PILOT_2025_CFOA_RECONSTRUCTION.md](PILOT_2025_CFOA_RECONSTRUCTION.md), with source inputs, results, and a tested calculation script.
- SNOA: [PILOT_2025_SNOA_RECONSTRUCTION.md](PILOT_2025_SNOA_RECONSTRUCTION.md), with source inputs, results, and a tested calculation script.
- Book-to-Market: [PILOT_2025_BM_RECONSTRUCTION.md](PILOT_2025_BM_RECONSTRUCTION.md), with six-company share-count/price inputs, results, and a tested calculation script.
- Earnings Yield and ROC: [PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md](PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md), with filing-derived EBIT mappings, EV inputs, results, and a tested calculation script.
