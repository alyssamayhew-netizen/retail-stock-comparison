# Historical track-record pilot universe

This is a **19-company pilot subset** selected from the existing US rows in `retail_company_scores.csv`. It is not a replacement universe and does not add companies to the live app.

The sample spans all nine US retail categories currently represented in the file. It deliberately includes some companies with shorter public trading histories (ACI, ETSY, ASO) so the audit can expose IPO/listing-history limitations rather than hide them.

## Proposed first audit window

- Target snapshots: July 1, 2018 through July 1, 2025 (annual).
- Each snapshot measures the following approximately 12 months, ending at the next July 1.
- The July 1, 2025 to July 1, 2026 period is complete as of December 6, 2026.
- July 1, 2026 is not a usable completed-period snapshot yet because its following 12-month holding period has not finished.
- A company is not eligible before its actual public trading history begins. A later IPO is not a missing-data error and must not be backfilled with future observations.

These are target dates only. The actual usable years will be determined by the historical filing, formula-input, price, and corporate-action audits.

## Pilot gates

For every company and snapshot, record:

1. Whether the company had publicly traded shares by the snapshot date.
2. The latest eligible annual filing date and fiscal period end.
3. Availability of each exact input needed by the app's Risk, Valuation, and Quality formulas.
4. The source and definition of each input; no unverified proxies or silent substitutions.
5. Price coverage for the entry and exit sessions and a consistent return convention.
6. Missing-data reasons, IPO constraints, ticker changes, and corporate-action limitations.

Do not calculate portfolio performance until the pilot has enough valid companies per snapshot and the selected holdings can all be followed through the holding period. If the sample or data is too small for a meaningful strategy portfolio, report company-level comparisons instead of manufacturing a portfolio result.

## Important interpretation

The pilot is drawn from today's app universe, so it has current-universe selection bias and survivorship limitations. It can demonstrate a retrospective estimate of the app's scoring logic on this fixed sample; it is not a survivorship-bias-free market-wide backtest.
