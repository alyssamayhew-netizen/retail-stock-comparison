"""Reconstruct exploratory Earnings Yield and ROC inputs for the July 1, 2025 pilot.

EBIT is filing-derived, but Yahoo Finance field parity remains unapproved.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_EY_ROC_PROXY_INPUTS.csv"
OUTPUT = ROOT / "PILOT_2025_EY_ROC_PROXY_RESULTS.csv"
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
        numbers = {key: float(row[key]) for key in (
            "shares_outstanding", "close_usd", "cash_usd_millions",
            "current_assets_usd_millions", "current_liabilities_usd_millions",
            "short_term_debt_usd_millions", "current_maturities_usd_millions",
            "long_term_debt_usd_millions", "noncontrolling_interest_usd_millions",
            "preferred_stock_usd_millions", "net_ppe_usd_millions",
            "nwc_usd_millions", "ebit_usd_millions",
        )}
        if numbers["shares_outstanding"] <= 0 or numbers["close_usd"] <= 0:
            raise ValueError(f"{ticker}: invalid shares or close")
        if numbers["net_ppe_usd_millions"] + numbers["nwc_usd_millions"] <= 0:
            raise ValueError(f"{ticker}: ROC denominator must be positive")
        market_cap = numbers["shares_outstanding"] * numbers["close_usd"] / 1_000_000
        total_debt = (numbers["short_term_debt_usd_millions"]
                      + numbers["current_maturities_usd_millions"]
                      + numbers["long_term_debt_usd_millions"])
        net_working_capital = (numbers["current_assets_usd_millions"]
                               - numbers["current_liabilities_usd_millions"])
        if not abs(net_working_capital - numbers["nwc_usd_millions"]) < 1e-6:
            raise ValueError(f"{ticker}: NWC input does not reconcile")
        ev = (market_cap + total_debt
              - (numbers["cash_usd_millions"] + net_working_capital)
              + numbers["preferred_stock_usd_millions"]
              + numbers["noncontrolling_interest_usd_millions"])
        if ev <= 0:
            raise ValueError(f"{ticker}: EV must be positive")
        ebit = numbers["ebit_usd_millions"]
        roc_denominator = numbers["net_ppe_usd_millions"] + net_working_capital
        results.append({
            "ticker": ticker,
            "snapshot_date": row["snapshot_date"],
            "market_cap_usd_millions": round(market_cap, 6),
            "total_debt_usd_millions": round(total_debt, 6),
            "net_working_capital_usd_millions": round(net_working_capital, 6),
            "enterprise_value_usd_millions": round(ev, 6),
            "ebit_usd_millions": ebit,
            "earnings_yield": ebit / ev,
            "net_ppe_usd_millions": numbers["net_ppe_usd_millions"],
            "roc": ebit / roc_denominator,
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
        print(f'{row["ticker"]}: EY {row["earnings_yield"]:.4%}; ROC {row["roc"]:.4%}')


if __name__ == "__main__":
    main()
