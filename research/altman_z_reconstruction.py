"""Reconstruct exploratory Altman Z inputs for the July 1, 2025 pilot."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_ALTMAN_Z_INPUTS.csv"
OUTPUT = ROOT / "PILOT_2025_ALTMAN_Z_RESULTS.csv"
EXPECTED = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}


def calculate(rows):
    results = []
    seen = set()
    for row in rows:
        ticker = row["ticker"]
        if ticker in seen:
            raise ValueError(f"Duplicate ticker: {ticker}")
        seen.add(ticker)
        if row["snapshot_date"] != "2025-07-01":
            raise ValueError(f"{ticker}: unexpected snapshot date")
        fields = (
            "total_assets_usd_millions", "working_capital_usd_millions",
            "retained_earnings_usd_millions", "ebit_usd_millions",
            "market_cap_usd_millions", "total_liabilities_usd_millions",
            "sales_usd_millions",
        )
        n = {field: float(row[field]) for field in fields}
        if n["total_assets_usd_millions"] <= 0 or n["total_liabilities_usd_millions"] <= 0:
            raise ValueError(f"{ticker}: assets and liabilities must be positive")
        if n["market_cap_usd_millions"] <= 0 or n["sales_usd_millions"] <= 0:
            raise ValueError(f"{ticker}: market cap and sales must be positive")
        ta = n["total_assets_usd_millions"]
        ratios = {
            "working_capital_to_assets": n["working_capital_usd_millions"] / ta,
            "retained_earnings_to_assets": n["retained_earnings_usd_millions"] / ta,
            "ebit_to_assets": n["ebit_usd_millions"] / ta,
            "market_cap_to_total_liabilities": n["market_cap_usd_millions"] / n["total_liabilities_usd_millions"],
            "sales_to_assets": n["sales_usd_millions"] / ta,
        }
        z = (
            0.012 * ratios["working_capital_to_assets"]
            + 0.014 * ratios["retained_earnings_to_assets"]
            + 0.033 * ratios["ebit_to_assets"]
            + 0.006 * ratios["market_cap_to_total_liabilities"]
            + 0.999 * ratios["sales_to_assets"]
        )
        results.append({
            "ticker": ticker,
            "snapshot_date": row["snapshot_date"],
            **{key: round(value, 12) for key, value in ratios.items()},
            "altman_z": z,
            "status": "filing_reconstructed_ebit_mapping_pending_yahoo_parity",
        })
    if seen != EXPECTED:
        raise ValueError(f"Expected exactly six pilot tickers; found {sorted(seen)}")
    return sorted(results, key=lambda row: row["ticker"])


def main():
    with INPUT.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    results = calculate(rows)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    for row in results:
        print(f'{row["ticker"]}: Altman Z {row["altman_z"]:.4f}')


if __name__ == "__main__":
    main()
