# Altman Z reconstruction — July 1, 2025 six-company pilot

## Status

Altman Z is reconstructed for all six pilot companies using the original five-part formula. These are **filing-based proxy results**, not provider-parity-approved Yahoo historical EBIT inputs. The component ratios below are shown as percentages where appropriate; market capitalization / liabilities is shown as a multiple.

## Formula

`Z = 0.012 × WC/TA + 0.014 × RE/TA + 0.033 × EBIT/TA + 0.006 × Market Cap/Total Liabilities + 0.999 × Sales/TA`

All financial statement amounts are USD millions. Market capitalization uses the July 1, 2025 close and the latest pre-snapshot share count documented in the BM reconstruction.

## Results

| Ticker | Working capital / assets | Retained earnings / assets | EBIT / assets | Market cap / liabilities | Sales / assets | Altman Z |
|---|---:|---:|---:|---:|---:|---:|
| WMT | -6.566% | 37.693% | 11.252% | 4.806x | 261.091% | 2.6453 |
| TGT | -2.328% | 14.004% | 9.818% | 1.095x | 184.469% | 1.8543 |
| HD | 3.144% | 93.148% | 22.604% | 4.149x | 165.955% | 1.7037 |
| LOW | 3.714% | -34.335% | 24.282% | 2.235x | 194.130% | 1.9564 |
| COST | -1.744% | 25.231% | 14.190% | 9.462x | 364.384% | 3.7050 |
| AZO | -8.194% | -25.762% | 22.057% | 2.837x | 107.648% | 1.0951 |

## Source mapping

- **Working capital:** current assets minus current liabilities from the verified July 1, 2025 annual filing inputs.
- **Retained earnings:** reported retained earnings for WMT, TGT, HD and COST; accumulated deficit/retained deficit for LOW and AZO, kept negative.
- **EBIT:** filing-derived values documented in [PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md](PILOT_2025_EY_ROC_PROXY_RECONSTRUCTION.md). The six-company set currently mixes operating-income proxies, an explicitly reported EBIT figure, and reconstructed EBIT values; this inconsistency is now under review in [PILOT_2025_YAHOO_FIELD_MAPPING_AUDIT.md](PILOT_2025_YAHOO_FIELD_MAPPING_AUDIT.md).
- **Market capitalization:** point-in-time close × latest pre-snapshot shares, from [PILOT_2025_BM_RECONSTRUCTION.md](PILOT_2025_BM_RECONSTRUCTION.md).
- **Total liabilities:** direct balance-sheet value where separately disclosed. Walmart is derived as total assets less total shareholders' equity and redeemable noncontrolling interest. AutoZone is derived as total assets less its negative stockholders' deficit.
- **Sales:** annual net sales/total revenue from the eligible 10-K.

## Limitations

- Historical Yahoo EBIT field parity has not been verified, so the EBIT-based components and final Z values remain proxies.
- Walmart's balance sheet presents liabilities, redeemable noncontrolling interest and equity together rather than a single total-liabilities line; redeemable noncontrolling interest is excluded from the derived amount.
- AutoZone's total liabilities are derived from the balance-sheet equation because the filed balance sheet presents total assets and a stockholders' deficit.
- The pilot uses a fixed six-company subset of the current app universe and has survivorship/current-universe bias.
- These are formula values, not cross-sectional percentiles, category scores or performance claims.

## Primary sources

- [Walmart FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm)
- [Target FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741925000018/tgt-20250201.htm)
- [Home Depot FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/354950/000035495025000085/hd-20250202.htm)
- [Lowe's FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/60667/000006066725000049/low-20250131.htm)
- [Costco FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm)
- [AutoZone FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/866787/000155837024013758/azo-20240831x10k.htm)
