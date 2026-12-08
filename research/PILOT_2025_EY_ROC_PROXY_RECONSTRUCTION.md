# Earnings Yield and ROC reconstruction — July 1, 2025 six-company pilot

## Status and formula

This is an exploratory, filing-based reconstruction of the original app formulas for all six pilot companies. **Provider parity with Yahoo Finance's historical EBIT field is not yet approved**, so these results are factor inputs for validation, not final peer scores.

Original formulas:

- Earnings Yield = EBIT / Enterprise Value.
- Enterprise Value = market capitalization + total debt - (cash + current assets - current liabilities) + preferred stock + minority interest.
- ROC = EBIT / (Net PPE + Net Working Capital).

Market capitalization uses July 1, 2025 raw Close × the latest disclosed shares outstanding before the snapshot. Debt is the sum of short-term borrowings, current maturities of long-term debt, and long-term debt. All financial values are USD millions.

## Results

| Ticker | EBIT used ($m) | EV ($m) | Earnings Yield | Net PPE + NWC ($m) | ROC |
|---|---:|---:|---:|---:|---:|
| WMT | 29,348 | 837,560.3 | 3.5040% | 102,867 | 28.5300% |
| TGT | 5,672 | 59,708.9 | 9.4994% | 31,677 | 17.9057% |
| HD | 21,727 | 419,969.3 | 5.1735% | 29,724 | 73.0958% |
| LOW | 10,466 | 160,263.5 | 6.5305% | 19,250 | 54.3688% |
| COST | 9,909 | 434,459.7 | 2.2808% | 27,814 | 35.6259% |
| AZO | 3,788.708 | 72,340.9 | 5.2373% | 4,776.055 | 79.3271% |

## EBIT mapping decisions

- **WMT:** operating income of $29,348m, retained as the same provisional EBIT proxy used in the existing Walmart formula audit.
- **TGT:** the 10-K explicitly reconciles EBIT of $5,672m (net earnings + income tax provision + net interest expense).
- **HD:** $21,727m reconstructed as net earnings + income tax provision + interest expense. This differs from reported operating income ($21,526m), reflecting interest income/other.
- **LOW:** operating income of $10,466m; this also reconciles to pretax earnings plus net interest.
- **COST:** $9,909m reconstructed as income before taxes ($9,740m) plus gross interest expense ($169m). Operating income alone is $9,285m.
- **AZO:** operating profit of $3,788.708m; this reconciles to income before taxes plus net interest expense.

The differences between operating income and EBIT in some issuers are exactly why the EBIT field mapping needs a separate parity check. These values must not be treated as interchangeable without validation.

## Formula checks and limitations

- The EV calculation uses the original cash adjustment exactly: cash + current assets - current liabilities. It is not simply market cap + debt - cash.
- NWC is independently checked against current assets minus current liabilities for every company.
- Net PPE + NWC is used for ROC exactly as the original app specifies.
- Debt excludes operating lease liabilities, matching the current debt-component mapping used in the SNOA work. Provider mapping sensitivity remains open.
- Minority interest is the noncontrolling-interest amount from the annual balance sheet; zero is used only where the filing showed no noncontrolling interest. Walmart's redeemable and nonredeemable noncontrolling interests remain separately treated as documented in its snapshot audit.
- EBIT inputs are filing-derived, but not all companies disclose a single identically defined EBIT line. Yahoo historical field parity is not yet verified.
- These are not percentile scores or portfolio results.

## Primary sources

- [Walmart FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm)
- [Target FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741925000018/tgt-20250201.htm)
- [Home Depot FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/354950/000035495025000085/hd-20250202.htm)
- [Lowe's FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/low-20250131.htm)
- [Costco FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm)
- [AutoZone FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/866787/000155837024013758/azo-20240831x10k.htm)
- Historical close and pre-snapshot shares: see [PILOT_2025_BM_RECONSTRUCTION.md](PILOT_2025_BM_RECONSTRUCTION.md).
