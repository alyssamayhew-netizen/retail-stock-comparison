# Decision: whether to import AOUT, GIFT, GROV, HVT, BURL, CATO, DG, BBW, FLXS, ROST, SGU, FIGS, RVLV, RENT, BARK, CPNG, and PTON manual historical facts into the live app

**Decision:** Do not import the July 2022 manual facts into `retail_company_scores.csv` or the live Streamlit app.

## Why

The app's two pages load the single current `retail_company_scores.csv` file. The Store page displays and ranks the current factor values and scores; The Fitting Room page uses live Yahoo Finance price history for a hypothetical forward investment illustration. Neither page has a historical-snapshot selector or a point-in-time financial-data model.

The manual AOUT, GIFT, GROV, HVT, BURL, CATO, DG, BBW, FLXS, ROST, SGU, FIGS, RVLV, RENT, and BARK facts recovered in this review are fiscal-2021 financial-statement values available before the July 1, 2022 historical snapshot. They are useful for validating historical coverage and for a future historical-backtesting dataset, but they are not substitutes for the current-period values already used to calculate the live scores.

Replacing the current GIFT or GROV fields with 2021 values would silently mix reporting periods, distort cross-company comparisons, and potentially change rankings for the wrong reason. In particular, the 2021 statements do not supply all the average balance-sheet inputs needed to reproduce every multi-year factor exactly. A blank current ROC for GROV must not be filled with a 2021 proxy derived from a different period.

## Approved handling

1. Keep `retail_company_scores.csv` on `main` unchanged.
2. Keep manually recovered facts for all reviewed companies in `research/GIFT_GROV_MANUAL_FACTS.csv`, with source, fiscal period, currency, treatment, confidence, and notes.
3. Keep the Giftify historical-price candidates separate from adjusted-close observations. Do not substitute zero-volume weekly quotes for daily prices.
4. If a historical backtest is added later, create a separate point-in-time dataset keyed by ticker and snapshot date. Store filing date, fiscal period end, source, currency, and treatment for every field. Apply only information publicly available by the snapshot date.
5. Before using manually transcribed facts in a score calculation, reconcile every metric definition (especially debt, leases, preferred stock, capex, and working capital) to the app's factor formulas.

## Current app rows

The live dataset already contains GIFT and GROV rows. GIFT has populated current factor values; GROV currently has a missing ROC value. This review does not establish a same-period, formula-complete replacement for either row. Preserve those live values and missingness until a current-period source review is performed.

## Conclusion

The manual recovery for all seventeen reviewed companies improves the research audit and documents what was knowable at the July 2022 snapshot. It does not justify changing the current scoring dataset. No changes to the main branch or live app are authorized by this research result.
