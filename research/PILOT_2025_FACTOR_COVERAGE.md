# July 1, 2025 six-company factor-input coverage

This is a transparent coverage checkpoint, not a scorecard. A status of `reconstructed` means a formula value has been assembled from historical inputs; it does not automatically mean every provider mapping has passed parity review.

| Factor | WMT | TGT | HD | LOW | COST | AZO |
|---|---|---|---|---|---|---|
| NWC / Total Assets | Verified | Verified | Verified | Verified | Verified | Verified |
| STA | Verified | Verified | Verified | Verified | Verified | Verified |
| SNOA | Reconstructed | Not yet | Not yet | Not yet | Not yet | Not yet |
| CFOA | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| Altman Z | Pending | Not yet | Not yet | Not yet | Not yet | Not yet |
| Book-to-Market | Reconstructed | Not yet | Not yet | Not yet | Not yet | Not yet |
| Earnings Yield | Reconstructed; EBIT proxy | Not yet | Not yet | Not yet | Not yet | Not yet |
| ROC | Reconstructed; EBIT proxy | Not yet | Not yet | Not yet | Not yet | Not yet |
| MS | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |
| MG | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed | Reconstructed |

## Interpretation

- NWC / Total Assets and STA are the only Risk inputs currently verified across all six companies.
- SNOA currently has a one-company reconstruction for Walmart. CFOA is now reconstructed for all six companies from four annual operating-cash-flow and capital-expenditure observations, divided by the latest annual Total Assets available at the snapshot. The annual-only denominator convention matches the original app's annual Yahoo balance-sheet series; quarterly balance sheets are intentionally excluded.
- Altman Z has not yet been reconstructed for the six-company snapshot.
- Book-to-Market, Earnings Yield and ROC have one-company reconstructions for Walmart. Earnings Yield and ROC use operating income as an EBIT proxy, so they are not yet provider-parity approved.
- MS and MG are reconstructed for all six companies from four annual gross-margin observations using the original Yahoo field mapping. These are filing-based reconstructions, not archived Yahoo downloads from the snapshot date.

## Important consequence

**Do not calculate or present full Risk, Valuation, Quality or Overall strategy scores yet.** The required inputs are not complete across the six companies, and some Walmart inputs still have explicit mapping limitations. The two-factor Risk pilot remains the only cross-company strategy demonstration currently available, and it is a reduced research variant rather than the live Risk category.

## Next data work

1. Reconcile SNOA components, including debt, common equity, minority interest and preferred stock, for the remaining five.
2. Determine whether EBIT and Invested Capital inputs can be mapped consistently enough to expand Earnings Yield and ROC.
3. Reconstruct Altman Z only where all five exact inputs are available.
4. Compare filing-reconstructed CFOA against archived/provider-equivalent Yahoo values if a defensible historical capture can be established.


## CFOA reconstruction artifact

The six-company CFOA calculation and its 24 annual source rows are documented in [PILOT_2025_CFOA_RECONSTRUCTION.md](PILOT_2025_CFOA_RECONSTRUCTION.md), with machine-readable inputs/results and a tested calculation script. These remain reconstructed values rather than archived Yahoo observations.
