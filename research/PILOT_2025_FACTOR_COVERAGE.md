# July 1, 2025 six-company factor-input coverage

This is a transparent coverage checkpoint, not a scorecard. A status of `reconstructed` means a formula value has been assembled from historical inputs; it does not automatically mean every provider mapping has passed parity review.

| Factor | WMT | TGT | HD | LOW | COST | AZO |
|---|---|---|---|---|---|---|
| NWC / Total Assets | Verified | Verified | Verified | Verified | Verified | Verified |
| STA | Verified | Verified | Verified | Verified | Verified | Verified |
| SNOA | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| CFOA | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| Altman Z | Pending | Not yet | Not yet | Not yet | Not yet | Not yet |
| Book-to-Market | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| Earnings Yield | Reconstructed; EBIT proxy | Not yet | Not yet | Not yet | Not yet | Not yet |
| ROC | Reconstructed; EBIT proxy | Not yet | Not yet | Not yet | Not yet | Not yet |
| MS | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| MG | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |

## Interpretation

- NWC / Total Assets and STA are the only Risk inputs currently verified across all six companies.
- SNOA and CFOA are reconstructed for all six companies. SNOA uses annual balance-sheet values for cash, financing debt, noncontrolling interest, preferred stock and common equity. Negative common equity at Lowe's and AutoZone is retained. CFOA uses four annual free-cash-flow observations divided by latest annual Total Assets. Both are filing-based reconstructions rather than archived Yahoo observations.
- Book-to-Market is now reconstructed for all six companies using common equity from the eligible annual 10-K, the July 1, 2025 raw closing price, and the latest shares-outstanding disclosure available before the snapshot. Share counts are not exact July 1 registers; the dates and sources are recorded in the BM input file.
- Altman Z has not yet been reconstructed for the six-company snapshot.
- Earnings Yield and ROC have one-company reconstructions for Walmart. Both use operating income as an EBIT proxy, so they are not yet provider-parity approved.
- MS and MG are reconstructed for all six companies from four annual gross-margin observations using the original Yahoo field mapping. These are filing-based reconstructions, not archived Yahoo downloads from the snapshot date.

## Important consequence

**Do not calculate or present full Risk, Valuation, Quality or Overall strategy scores yet.** The required inputs are not complete across the six companies, and some reconstructed inputs still have explicit provider-mapping limitations. The two-factor Risk pilot remains the only cross-company strategy demonstration currently available, and it is a reduced research variant rather than the live Risk category.

## Reconstruction artifacts

- CFOA: [PILOT_2025_CFOA_RECONSTRUCTION.md](PILOT_2025_CFOA_RECONSTRUCTION.md), with source inputs, results, and a tested calculation script.
- SNOA: [PILOT_2025_SNOA_RECONSTRUCTION.md](PILOT_2025_SNOA_RECONSTRUCTION.md), with source inputs, results, and a tested calculation script.
- Book-to-Market: [PILOT_2025_BM_RECONSTRUCTION.md](PILOT_2025_BM_RECONSTRUCTION.md), with six-company share-count/price inputs, results, and a tested calculation script.
