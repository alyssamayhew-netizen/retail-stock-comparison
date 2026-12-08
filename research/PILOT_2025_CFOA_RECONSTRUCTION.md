# CFOA reconstruction — July 1, 2025 six-company pilot

## Formula and scope

This reconstructs the original app's CFOA calculation for the six-company research sample:

\[
\mathrm{CFOA}=\frac{\sum_{i=1}^{4}(\mathrm{Operating\ Cash\ Flow}_i-\mathrm{Capital\ Expenditures}_i)}
{\mathrm{Latest\ Annual\ Total\ Assets\ at\ Snapshot}}
\]

All amounts are USD millions. Annual cash flow observations are ordered newest to oldest. The latest annual Total Assets denominator is the latest eligible annual balance sheet available by July 1, 2025. Quarterly balance sheets are excluded to preserve the original app's annual Yahoo balance-sheet cadence and the annual-only pilot convention. No post-snapshot filing is used.

## Results

| Ticker | Four-year FCF sum ($m) | Latest annual assets ($m) | Assets fiscal year | CFOA |
|---|---:|---:|---:|---:|
| WMT | 50,839 | 260,823 | 2025 | 19.4918% |
| TGT | 9,616 | 57,769 | 2025 | 16.6456% |
| HD | 59,772 | 96,119 | 2024 | 62.1854% |
| LOW | 28,894 | 43,102 | 2024 | 67.0363% |
| COST | 22,245 | 69,831 | 2024 | 31.8555% |
| AZO | 9,511.071 | 17,176.538 | 2024 | 55.3725% |

## Input sources and reconstruction notes

- **WMT:** FY2025–FY2022 operating cash flow and capex from the FY2025/FY2024 10-K annual statement inputs already audited in `WMT_2025_ANNUAL_INPUTS.csv`.
- **TGT:** FY2025–FY2023 from the FY2025 10-K; FY2022 from the FY2023 10-K. The FY2023 fiscal year had 53 weeks, as disclosed in the annual report.
- **HD:** FY2024–FY2022 from the FY2024 10-K; FY2021 from the FY2022 10-K.
- **LOW:** FY2024–FY2022 from the FY2024 10-K; FY2021 from the FY2022 10-K.
- **COST:** FY2024–FY2022 from the FY2024 10-K; FY2021 from the FY2022 10-K.
- **AZO:** FY2024–FY2022 from the FY2024 10-K; FY2021 from the FY2021 10-K. AutoZone reports in thousands; values are converted to USD millions.

Primary filing links:
- WMT: https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm
- TGT: https://www.sec.gov/Archives/edgar/data/27419/000002741925000018/tgt-20250201.htm and https://www.sec.gov/Archives/edgar/data/27419/000002741924000032/tgt-20240203.htm
- HD: https://www.sec.gov/Archives/edgar/data/354950/000035495025000085/hd-20250202.htm and https://www.sec.gov/Archives/edgar/data/354950/000035495024000062/hd-20240128.htm
- LOW: https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/low-20250131.htm and https://www.sec.gov/Archives/edgar/data/60667/000006066724000033/low-20240202.htm
- COST: https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm and https://www.sec.gov/Archives/edgar/data/909832/000090983222000021/cost-20220828.htm
- AZO: https://www.sec.gov/Archives/edgar/data/866787/000155837024013758/azo-20240831x10k.htm and https://investors.autozone.com/static-files/d9871f9c-847a-4a9b-bf96-1709a08608f5

Additional cross-check sources for the cash-flow/capex series include Target's FY2025 annual report, Home Depot's FY2024 earnings release, Lowe's FY2024 annual report, Costco's FY2022 annual report, and AutoZone's FY2024 and FY2021 filings.

## Limitations

- This is a filing-based reconstruction of Yahoo's annual Free Cash Flow field as operating cash flow less capital expenditures. It is not an archived yfinance download from July 2025.
- Annual cash flow and annual balance-sheet denominator cadence are kept consistent with the original app; the newer quarterly balance-sheet values filed before the snapshot are intentionally not used.
- CFOA is one input to Risk, not a standalone assessment. No percentile ranks, category scores, portfolio performance or investment recommendation are implied.
- The fixed six-company current-app sample has survivorship/current-universe bias.
