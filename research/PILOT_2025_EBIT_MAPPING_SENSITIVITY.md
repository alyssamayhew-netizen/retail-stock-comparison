# EBIT mapping sensitivity — July 1, 2025 pilot

## Purpose

The recovered original financial_analysis.py reads the latest non-null annual income-statement row named EBIT for Earnings Yield, ROC and Altman Z. The original source does not itself establish how Yahoo populated that row in July 2025. This sensitivity applies one consistent filing-reported operating-income/profit candidate to all six companies, while keeping the current mixed filing proxies as the comparison case.

This is a sensitivity analysis, not proof that operating income exactly reproduces Yahoo's historical EBIT row.

## Factor values: current proxy vs operating-income sensitivity

| Ticker | Current EY | Operating-income EY | Current ROC | Operating-income ROC | Current Z | Operating-income Z |
|---|---:|---:|---:|---:|---:|---:|
| AZO | 5.2373% | 5.2373% | 79.3271% | 79.3271% | 1.0951 | 1.0951 |
| COST | 2.2808% | 2.1371% | 35.6259% | 33.3825% | 3.7050 | 3.7047 |
| HD | 5.1735% | 5.1256% | 73.0958% | 72.4196% | 1.7037 | 1.7036 |
| LOW | 6.5305% | 6.5305% | 54.3688% | 54.3688% | 1.9564 | 1.9564 |
| TGT | 9.4994% | 9.3219% | 17.9057% | 17.5711% | 1.8543 | 1.8543 |
| WMT | 3.5040% | 3.5040% | 28.5300% | 28.5300% | 2.6453 | 2.6453 |

## Strategy comparison

SPY adjusted return: **+22.0794%**.

| Strategy | Current proxy top three | Current return | Operating-income top three | Operating-income return |
|---|---|---:|---|---:|
| Risk | LOW, COST, WMT | +1.6591% | LOW, COST, WMT | +1.6591% |
| Valuation | TGT, WMT, HD | +13.0549% | TGT, WMT, HD | +13.0549% |
| Quality | AZO, HD, LOW | -5.9898% | AZO, HD, LOW | -5.9898% |
| Overall | LOW, HD, AZO | -5.9898% | LOW, HD, AZO | -5.9898% |

Current Overall order: LOW, HD, AZO, WMT, TGT, COST.
Operating-income Overall order: LOW, HD, AZO, WMT, TGT, COST.

## Interpretation and limitations

- The original source confirms the field key EBIT, not a direct request for the Operating Income row.
- Legacy yfinance field documentation maps ebit to Yahoo's Operating Income or Loss line. Yahoo's newer dataset has changed EBIT methodology, including interest net of interest earned; the new methodology also recalculates some past-period figures.
- The six-company operating-income sensitivity is therefore a consistent candidate scenario, not an authenticated 2025 Yahoo data snapshot.
- Market capitalization, enterprise value, ROC capital denominator, all non-EBIT factors and forward returns are held constant between scenarios.
- Percentiles remain relative to only these six pilot stocks; the sample has current-universe/survivorship bias and is not statistically meaningful.

Sources: original saved app module Pasted text(2).txt; legacy yfinance field mapping https://github.com/Ljupch0/yfinance/blob/master/README.Rmd; Yahoo methodology notice https://help.yahoo.com/kb/finance-for-web/financial-statements-yahoo-finance-changing-sln37694.html.
