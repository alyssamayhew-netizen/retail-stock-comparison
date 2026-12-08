"""Reconstruct SNOA for the six-company July 1, 2025 pilot from filed balance sheets."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_SNOA_INPUTS.csv"
OUTPUT = ROOT / "PILOT_2025_SNOA_RESULTS.csv"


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
        if row["annual_filing_date"] > row["snapshot_date"]:
            raise ValueError(f"{ticker}: filing was not available at snapshot")
        total_assets = float(row["total_assets_usd_millions"])
        cash = float(row["cash_and_equivalents_usd_millions"])
        short_debt = float(row["short_term_borrowings_usd_millions"])
        current_maturities = float(row["current_maturities_long_term_debt_usd_millions"])
        long_debt = float(row["long_term_debt_usd_millions"])
        minority = float(row["noncontrolling_interest_usd_millions"])
        preferred = float(row["preferred_stock_usd_millions"])
        common_equity = float(row["common_stock_equity_usd_millions"])
        if total_assets <= 0 or cash < 0:
            raise ValueError(f"{ticker}: invalid total assets or cash")
        operating_assets = total_assets - cash
        total_debt = short_debt + current_maturities + long_debt
        operating_liabilities = total_assets - total_debt - minority - preferred - common_equity
        snoa_amount = operating_assets - operating_liabilities
        results.append({
            "ticker": ticker,
            "snapshot_date": row["snapshot_date"],
            "operating_assets_usd_millions": round(operating_assets, 6),
            "operating_liabilities_usd_millions": round(operating_liabilities, 6),
            "total_debt_usd_millions": round(total_debt, 6),
            "noncontrolling_interest_usd_millions": minority,
            "preferred_stock_usd_millions": preferred,
            "common_stock_equity_usd_millions": common_equity,
            "snoa_numerator_usd_millions": round(snoa_amount, 6),
            "total_assets_usd_millions": total_assets,
            "snoa": snoa_amount / total_assets,
            "status": "reconstructed_from_filed_annual_balance_sheet",
        })
    if seen != {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}:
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
        print(f'{row["ticker"]}: {row["snoa"]:.6%}')


if __name__ == "__main__":
    main()
