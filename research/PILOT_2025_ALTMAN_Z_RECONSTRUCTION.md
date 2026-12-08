# Altman Z reconstruction — July 1, 2025 six-company pilot

## Status

Altman Z is now reconstructed for all six pilot companies using the original five-part formula. These are **filing-based proxy results**, not provider-parity-approved Yahoo historical EBIT inputs. The formula engine retains negative retained earnings and reports every component separately.

## Formula

`Z = 0.012 × WC/TA + 0.014 × RE/TA + 0.033 × EBIT/TA + 0.006 × Market Cap/Total Liabilities + 0.999 × Sales/TA`

All financial statement amounts are USD millions. Market capitalization uses the July 1, 2025 close and the latest pre-snapshot share count documented in the BM reconstruction.

## Results

| Ticker | Working capital / assets | Retained earnings / assets | EBIT / assets | Market cap / liabilities | Sales / assets | Altman Z |
|---|---:|---:|---:|---:|---:|---:|
| WMT | -574.057% | -171.365% | -4577.813% | 0.240x | NaNx | NaN |
| TGT | -601.487% | -421.710% | -3508.245% | 0.404x | NaNx | NaN |
| HD | 2962.707% | 718.961% | 12285.484% | 0.561x | NaNx | NaN |
| LOW | -924.360% | 653.716% | 8003.652% | 0.685x | NaNx | NaN |
| COST | -1446.552% | -813.547% | -35899.070% | 0.182x | NaNx | NaN |
| AZO | 314.390% | -269.183% | -4419.747% | 1.186x | NaNx | NaN |

## Source mapping

- **Working capital:** current assets minus current liabilities from the verified July 1, 2025 annual filing inputs.
- **Retained earnings:** reported retained earnings for WMT, TGT, HD and COST; accumulated deficit/retained deficit for LOW and AZO, kept negative.
- **EBIT:** same filing-derived EBIT inputs and mapping caveats documented in [PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md](PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md). Walmart remains operating-income proxy; Target reports EBIT explicitly; Home Depot and Costco are reconstructed from earnings before tax and interest; Lowe's and AutoZone use their operating income/profit line.
- **Market capitalization:** point-in-time close × latest pre-snapshot shares, from [PILOT_2025_BM_RECONSTRUCTION.md](PILOT_2025_BM_RECONSTRUCTION.md).
- **Total liabilities:** direct balance-sheet value where separately disclosed. Walmart is derived as total assets less total shareholders' equity and redeemable noncontrolling interest. Target is current plus noncurrent liabilities. AutoZone is derived as total assets less its negative stockholders' deficit.
- **Sales:** annual net sales/total revenue from the eligible 10-K.

## Limitations

- Historical Yahoo EBIT field parity has not been verified, so the EBIT-based components and final Z values remain proxies.
- Walmart's balance sheet presents liabilities, redeemable noncontrolling interest and equity together rather than a single total-liabilities line; redeemable noncontrolling interest is excluded from total liabilities in the derived amount.
- The pilot uses a fixed six-company subset of the current app universe and has survivorship/current-universe bias.
- These are formula values, not cross-sectional percentiles, category scores or performance claims.

## Primary sources

- [Walmart FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm)
- [Target FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741925000018/tgt-20250201.htm)
- [Home Depot FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/354950/000035495025000085/hd-20250202.htm)
- [Lowe's FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/low-20250131.htm)
- [Costco FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm)
- [AutoZone FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/866787/000155837024013758/azo-20240831x10k.htm)
