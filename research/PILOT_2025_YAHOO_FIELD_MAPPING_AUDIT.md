# Yahoo Finance field-mapping audit — July 1, 2025 pilot

## Purpose

This note checks whether the filing-derived inputs used in the six-company pilot are comparable to the Yahoo Finance fields used by the original Streamlit app. It does **not** certify that a current Yahoo download reproduces the historical values Yahoo served in 2025.

## Key finding: EBIT is not consistently mapped yet

The original app retrieved statements through `yfinance`. A legacy Yahoo/yfinance field mapping documents `ebit` as Yahoo's **Operating Income or Loss** line. Separately, Yahoo's current Help documentation says its newer financial-statement dataset changed methodology and now calculates EBIT using interest net of interest earned. These are not sufficient to prove what exact historical EBIT values the original app received at the July 1, 2025 snapshot.

Sources:
- Legacy yfinance field mapping: https://github.com/Ljupch0/yfinance/blob/master/README.Rmd (income-statement mapping lists `ebit = Operating Income or Loss`).
- Yahoo Finance Help, “Financial statements on Yahoo Finance are changing”: https://help.yahoo.com/kb/finance-for-web/financial-statements-yahoo-finance-changing-sln37694.html (states that the new EBIT calculation uses interest net of interest earned).

**Decision:** Do not approve the current mixed EBIT inputs as provider-parity validated. For a consistent sensitivity case, the most defensible legacy-field candidate is the issuer's reported operating income / operating profit line for all six companies. Keep this as a candidate until the original `financial_analysis.py` implementation or an archived Yahoo response confirms the precise row used.

## Six-company EBIT mapping comparison

All values are USD millions and come from the annual filing available before the July 1, 2025 snapshot.

| Ticker | Current pilot EBIT input | Candidate operating income / profit | Mapping observation |
|---|---:|---:|---|
| WMT | 29,348 | 29,348 | Same filed operating income line |
| TGT | 5,672 | 5,566 | Current value is the disclosed EBIT reconciliation, not operating income |
| HD | 21,727 | 21,526 | Current value is reconstructed net earnings + tax + interest; operating income is separately reported |
| LOW | 10,466 | 10,466 | Same filed operating income line |
| COST | 9,909 | 9,285 | Current value is reconstructed pretax income + gross interest; operating income is separately reported |
| AZO | 3,788.708 | 3,788.708 | Filed operating profit line |

The mismatch is material for consistency. TGT, HD and COST currently use a different construction from WMT, LOW and AZO. The current EY, ROC and Altman Z results must therefore remain labelled **provisional filing proxies**. Do not silently mix these EBIT definitions in a final backtest.

## Total liabilities mapping

The Altman Z denominator is total liabilities, not total debt.

- **TGT, HD, LOW and COST:** the pilot uses the separately reported total-liabilities balance-sheet amount.
- **WMT:** total liabilities are derived as total assets less total shareholders' equity and redeemable noncontrolling interest, because the statement presentation separates those balance-sheet sections. This is an explicit balance-sheet reconciliation, not a debt-only substitute.
- **AZO:** total liabilities are derived as total assets less the reported stockholders' deficit. The deficit is negative, so liabilities exceed assets.

These balance-sheet equations reconcile to the reported balance-sheet totals in the source inputs. The remaining caveat is that issuer presentation/classification must be preserved, especially where redeemable noncontrolling interests or temporary equity appear separately.

## Enterprise-value and debt mapping

The pilot's EY formula uses:
- historical market capitalization = July 1 raw close × latest pre-snapshot disclosed shares;
- total debt = short-term borrowings + current maturities of long-term debt + long-term debt;
- cash adjustment = cash + current assets − current liabilities;
- preferred stock and noncontrolling interest as separate EV additions.

This matches the recovered original app formula as currently documented, but debt excludes operating lease liabilities. We have not yet proven that every Yahoo debt component used by the original app maps exactly to this three-line SEC reconstruction. Keep that limitation visible.

## Required next validation

1. Recover the exact `financial_analysis.py` source used by the original app and confirm which row labels it reads for EBIT, total liabilities, and debt.
2. If the source is unavailable, obtain a reproducible archived Yahoo/yfinance statement response for the relevant historical period. Current Yahoo statements are not a substitute for a 2025 point-in-time provider snapshot.
3. Recalculate EY, ROC, and Altman Z under one consistent EBIT mapping (operating income) as a clearly labelled sensitivity case; compare rankings and portfolio outcomes against the current mixed-proxy case.
4. Keep both scenarios separate until evidence supports choosing one.

## Scope and caution

This is a six-company, current-universe pilot with survivorship bias. The mapping review does not validate the entire model, the peer universe, historical shares, market prices, or realized returns. No live Store or Fitting Room files are changed by this research.
