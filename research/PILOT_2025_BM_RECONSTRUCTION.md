# Six-company Book-to-Market reconstruction — July 1, 2025

## Formula and timing

The original app formula is **Book-to-Market = Common Stock Equity / Market Capitalization**.

Market capitalization is reconstructed as the July 1, 2025 split-adjusted closing price multiplied by the latest disclosed common shares outstanding on or before the snapshot. Prices are the recorded Yahoo Finance raw Close observations in `YAHOO_PRICE_PILOT_2025_2026.csv`; adjusted close is not used for market capitalization. Common equity comes from the latest eligible annual 10-K filed by the snapshot. All equity and market-cap figures below are USD millions.

Share counts are not exactly July 1 counts; they are the latest available cover-page counts from eligible pre-snapshot filings. This is a transparent point-in-time proxy, not a claim that share counts remained unchanged through July 1.

## Results

| Ticker | Shares as of | Shares outstanding | July 1 close | Market cap ($m) | Common equity ($m) | BM |
|---|---|---:|---:|---:|---:|---:|
| WMT | 2025-06-04 | 7,980,418,164 | $98.24 | 783,996.3 | 91,013 | 11.6089% |
| TGT | 2025-05-23 | 454,365,901 | $103.85 | 47,185.9 | 14,666 | 31.0813% |
| HD | 2025-05-20 | 994,927,985 | $373.16 | 371,267.3 | 6,640 | 1.7885% |
| LOW | 2025-05-27 | 560,437,659 | $228.64 | 128,138.5 | -14,231 | -11.1060% |
| COST | 2025-05-28 | 443,477,086 | $985.96 | 437,250.7 | 23,622 | 5.4024% |
| AZO | 2025-06-06 | 16,728,714 | $3718.59 | 62,207.2 | -4,749.614 | -7.6351% |

## Source and mapping notes

- Walmart shares: 7,980,418,164 as of June 4, 2025, from its June 6 10-Q. Common equity is from the FY2025 10-K.
- Target shares: 454,365,901 as of May 23, 2025, from its Q1 FY2025 10-Q. Common equity is from the FY2024 10-K.
- Home Depot shares: 994,927,985 as of May 20, 2025, from its Q1 FY2025 10-Q. Common equity is from the FY2024 10-K.
- Lowe's shares: 560,437,659 as of May 27, 2025, from its Q1 FY2025 10-Q. Common equity is from the FY2024 10-K.
- Costco shares: 443,477,086 as of May 28, 2025, from its Q3 FY2025 10-Q. Common equity is from the FY2024 10-K.
- AutoZone shares: 16,728,714 as of June 6, 2025, from its Q3 FY2025 10-Q. Common equity is from the FY2024 10-K.

The negative book-to-market values for Lowe's and AutoZone are intentional: both companies reported negative common shareholders' equity at the annual snapshot. They are not zeroed or removed.

## Limitations

- Shares are the latest available pre-snapshot disclosure, not an exact July 1 share register.
- Yahoo raw Close is an unofficial market-data source and may be revised.
- Book-to-market is a reconstructed point-in-time factor input, not a peer percentile or strategy score.
- This does not validate the remaining Valuation category. Earnings Yield and ROC still need consistent historical EBIT/EV inputs and mapping review.

## Primary filing links

- [Walmart Q1 FY2026 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416925000090/wmt-20250430.htm)
- [Target Q1 FY2025 10-Q](https://www.sec.gov/Archives/edgar/data/27419/000002741925000101/tgt-20250503.htm)
- [Home Depot Q1 FY2025 10-Q](https://www.sec.gov/Archives/edgar/data/354950/000035495025000165/hd-20250504.htm)
- [Lowe's Q1 FY2025 10-Q](https://www.sec.gov/Archives/edgar/data/60667/000006066725000104/low-20250502.htm)
- [Costco Q3 FY2025 10-Q](https://www.sec.gov/Archives/edgar/data/909832/000090983225000033/cost-20250511.htm)
- [AutoZone Q3 FY2025 10-Q](https://www.sec.gov/Archives/edgar/data/866787/000155837025008618/azo-20250510x10q.htm)
