"""Reconstruct the original four-year CFOA formula for the six-company 2025 pilot."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_CFOA_INPUTS.csv"
OUTPUT = ROOT / "PILOT_2025_CFOA_RESULTS.csv"


def calculate(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["ticker"]].append(row)
    results = []
    for ticker, company_rows in sorted(grouped.items()):
        company_rows.sort(key=lambda r: int(r["fiscal_year"]), reverse=True)
        if len(company_rows) != 4:
            raise ValueError(f"{ticker}: expected four annual observations")
        assets = {float(r["latest_annual_total_assets_usd_millions"]) for r in company_rows}
        asset_years = {int(r["assets_fiscal_year"]) for r in company_rows}
        filing_dates = {r["latest_annual_filing_date"] for r in company_rows}
        if len(assets) != 1 or len(asset_years) != 1 or len(filing_dates) != 1:
            raise ValueError(f"{ticker}: inconsistent annual asset denominator metadata")
        fcf_sum = sum(float(r["free_cash_flow_usd_millions"]) for r in company_rows)
        denominator = assets.pop()
        if denominator <= 0:
            raise ValueError(f"{ticker}: total assets must be positive")
        results.append({
            "ticker": ticker,
            "snapshot_date": "2025-07-01",
            "four_year_fcf_sum_usd_millions": round(fcf_sum, 6),
            "latest_annual_total_assets_usd_millions": round(denominator, 6),
            "assets_fiscal_year": asset_years.pop(),
            "latest_annual_filing_date": filing_dates.pop(),
            "cfoa": fcf_sum / denominator,
            "status": "reconstructed_from_filed_annual_inputs",
        })
    return results


def main():
    with INPUT.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    results = calculate(rows)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    for row in results:
        print(f'{row["ticker"]}: {row["cfoa"]:.6%}')


if __name__ == "__main__":
    main()
