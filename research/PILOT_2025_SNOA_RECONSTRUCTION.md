# SNOA reconstruction — July 1, 2025 six-company pilot

## Formula

The reconstruction follows the original app's operating-asset / operating-liability calculation:

\[
\mathrm{Operating\ Assets}=\mathrm{Total\ Assets}-\mathrm{Cash}
\]

\[
\mathrm{Operating\ Liabilities}=\mathrm{Total\ Assets}-\mathrm{Short\ Debt}-\mathrm{Current\ Maturities\ of\ LT\ Debt}-\mathrm{Long\ Debt}-\mathrm{NCI}-\mathrm{Preferred\ Stock}-\mathrm{Common\ Equity}
\]

\[
\mathrm{SNOA}=\frac{\mathrm{Operating\ Assets}-\mathrm{Operating\ Liabilities}}{\mathrm{Total\ Assets}}
\]

All values are USD millions. Debt includes short-term borrowings, current maturities of long-term debt and long-term debt where separately reported. Operating lease liabilities are not included in debt, matching the original formula's debt inputs. Common equity is kept separate from noncontrolling interest. Explicitly reported zero preferred stock / minority interest is entered as zero; missing values are not silently filled.

## Results

| Company | Total debt ($m) | Common equity ($m) | SNOA |
|---|---:|---:|---:|
| AutoZone (AZO) | 9,024.381 | (4,749.614) | **23.15%** |
| Costco (COST) | 5,897 | 23,622 | **28.09%** |
| Home Depot (HD) | 53,383 | 6,640 | **60.72%** |
| Lowe's (LOW) | 35,487 | (14,231) | **45.23%** |
| Target (TGT) | 15,940 | 14,666 | **44.74%** |
| Walmart (WMT) | 39,067 | 91,013 | **48.86%** |

## Filing sources and inputs

- **WMT:** FY2025 10-K filed March 14, 2025. Existing Walmart audited snapshot inputs; common equity $91,013m, noncontrolling interest $6,408m, cash $9,037m, debt components $3,068m + $2,598m + $33,401m, preferred stock $0.
- **TGT:** FY2024 10-K filed March 12, 2025. Cash $4,762m; current debt $1,636m; long-term debt $14,304m; common equity $14,666m; assets $57,769m. Filing lines show cash, assets, debt and equity; no preferred stock was issued.
- **HD:** FY2024 10-K filed March 21, 2025. Cash $1,659m; short-term debt $316m; current maturities $4,582m; long-term debt $48,485m; common equity $6,640m; assets $96,119m.
- **LOW:** FY2024 10-K filed March 24, 2025. Cash $1,761m; current maturities $2,586m; long-term debt $32,901m; shareholders' deficit $(14,231)m; assets $43,102m; preferred stock explicitly none.
- **COST:** FY2024 10-K filed October 9, 2024. Cash $9,906m; current debt $103m; long-term debt $5,794m; total equity $23,622m; assets $69,831m. Noncontrolling interests were zero at September 1, 2024; preferred stock explicitly none.
- **AZO:** FY2024 10-K filed October 28, 2024. USD-thousands amounts converted to millions: cash $298.172m; long-term debt $9,024.381m; shareholders' deficit $(4,749.614)m; assets $17,176.538m; preferred stock explicitly none.

Primary filing URLs:
- WMT: https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm
- TGT: https://www.sec.gov/Archives/edgar/data/27419/000002741925000018/tgt-20250201.htm
- HD: https://www.sec.gov/Archives/edgar/data/354950/000035495025000085/hd-20250202.htm
- LOW: https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/low-20250131.htm
- COST: https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm
- AZO: https://www.sec.gov/Archives/edgar/data/866787/000155837024013758/azo-20240831x10k.htm

## Important interpretation and limitations

- This is a filing-based reconstruction of the original Yahoo annual balance-sheet inputs, not an archived yfinance download from July 1, 2025.
- The six companies' annual filings were all available before the snapshot date. Quarterly balance sheets are excluded to preserve the annual-only pilot convention.
- The formula's debt mapping excludes operating lease liabilities and uses financing debt only. The original app's exact Yahoo field mapping still requires parity review.
- Lowe's and AutoZone report negative common shareholders' equity. These negative values are intentionally retained, not coerced to zero.
- Costco's total equity is used as common equity because the filing's year-end noncontrolling-interest balance is zero.
- SNOA is one Risk input, not a standalone company assessment. No peer percentiles, category scores, portfolio performance or investment recommendation are implied.
- The fixed six-company current-app sample has survivorship/current-universe bias.
