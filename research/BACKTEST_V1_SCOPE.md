# Backtest Version 1 — reduced scope

This is the agreed first release target. It replaces the ambition of a comprehensive institutional-grade historical database with a small, clearly labelled experiment that can be expanded later.

## User-facing goal

Let a user compare how simple retail-stock selection strategies would have performed historically, with transparent assumptions and an appropriate market benchmark.

## Version 1 scope

- **Market:** US-listed retail stocks only. The live Store continues to support its existing US and Canadian universe.
- **Rebalance:** Once per year.
- **Strategies:** Overall, Risk, Valuation, and Quality, using the existing app's scoring definitions where historical inputs can be validated.
- **Benchmark:** One broad US equity benchmark with compatible dates and return treatment.
- **Outputs:** Portfolio growth, cumulative return, annualized return, volatility, and maximum drawdown.
- **Interface:** A separate backtesting page; do not modify the existing Store or Fitting Room while the data engine is being validated.
- **Expansion:** More markets, more frequent rebalancing, richer universes, and additional diagnostics are future enhancements, not V1 requirements.

## Data and integrity rules

1. Use only financial information that was publicly available by each annual rebalance date. A fiscal period-end date is not the same as a public filing date.
2. Use a consistent, documented price-return or total-return convention for both the portfolio and benchmark.
3. Do not silently substitute formula inputs. If a historical input cannot be mapped reliably to the notebook's formula, mark that input unavailable and exclude or disclose the affected company according to a documented rule.
4. Measure the actual usable universe before choosing the final date range. Do not promise a fixed number of years or companies in advance.
5. Include delisted securities when the selected source supports them. If coverage cannot be demonstrated, label the results as limited and potentially survivorship-biased; do not describe them as a complete market backtest.
6. Do not publish performance figures until the data, calculations, corporate-action treatment, and a small hand-checked sample pass review.

## Deliberate non-goals for V1

- A complete historical ticker-to-CIK database for every US issuer.
- Canadian backtesting.
- Intraday or monthly rebalancing.
- Complex transaction-cost, tax, or slippage modelling.
- A promise of a survivorship-bias-free universe before the underlying source coverage is verified.
- Changes to the live Store, Fitting Room, or their scoring logic merely to accommodate backtesting.

## Build order

1. Inspect the existing notebook's score definitions and document which inputs can be reproduced from historical public filings.
2. Validate one practical historical price source and one benchmark source.
3. Build a small end-to-end sample for a few companies and annual dates.
4. Verify filing-date cutoffs, returns, splits/dividends, and portfolio arithmetic by hand.
5. Expand the eligible sample only as far as the data supports.
6. Add the separate Streamlit page after the engine produces reproducible results.

**Status:** Scope agreed; data acquisition and validation are still in progress. This document is a plan, not a claim that a working or validated backtest already exists.
