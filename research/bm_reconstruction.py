"""Reconstruct point-in-time book-to-market for the six-company July 1, 2025 pilot."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_BM_INPUTS.csv"
OUTPUT = ROOT / "PILOT_2025_BM_RESULTS.csv"
EXPECTED = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}


def calculate(rows):
    results = []
    seen = set()
    for row in rows:
        ticker = row["ticker"]
        if ticker in seen:
            raise ValueError(f"Duplicate ticker: {ticker}")
        seen.add(ticker)
        if row["snapshot_date"] != "2025-07-01" or row["price_date"] != row["snapshot_date"]:
            raise ValueError(f"{ticker}: price/snapshot date mismatch")
        if row["shares_as_of_date"] > row["snapshot_date"]:
            raise ValueError(f"{ticker}: share count is from after snapshot")
        shares = float(row["shares_outstanding"])
        close = float(row["close_usd"])
        equity = float(row["common_stock_equity_usd_millions"])
        if shares <= 0 or close <= 0:
            raise ValueError(f"{ticker}: shares and close must be positive")
        market_cap = shares * close / 1_000_000
        results.append({
            "ticker": ticker,
            "snapshot_date": row["snapshot_date"],
            "shares_as_of_date": row["shares_as_of_date"],
            "shares_outstanding": int(shares),
            "close_usd": close,
            "market_cap_usd_millions": round(market_cap, 6),
            "common_stock_equity_usd_millions": equity,
            "book_to_market": equity / market_cap,
            "status": "reconstructed_from_pre_snapshot_share_count_and_snapshot_close",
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
        print(f'{row["ticker"]}: market cap ${row["market_cap_usd_millions"]:,.1f}m; BM {row["book_to_market"]:.4%}')


if __name__ == "__main__":
    main()
