"""Validate that the historical pilot remains a subset of the live app universe.

This checks membership and metadata only; it does not imply historical data coverage.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_rows(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open("r", newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def validate_pilot(pilot_path: str | Path, universe_path: str | Path) -> list[dict[str, str]]:
    pilot = read_rows(pilot_path)
    universe = read_rows(universe_path)
    if not pilot:
        raise ValueError("Pilot file contains no companies.")

    required_pilot = {"ticker", "company", "category_universe", "country"}
    if not required_pilot.issubset(pilot[0]):
        raise ValueError(f"Pilot missing columns: {sorted(required_pilot - set(pilot[0]))}")
    required_universe = {"Ticker", "Company", "Category_Universe", "Country"}
    if not universe or not required_universe.issubset(universe[0]):
        raise ValueError("Universe file is missing required columns.")

    universe_by_ticker = {row["Ticker"].strip().upper(): row for row in universe}
    seen: set[str] = set()
    validated = []
    for row in pilot:
        ticker = row["ticker"].strip().upper()
        if not ticker:
            raise ValueError("Pilot contains a blank ticker.")
        if ticker in seen:
            raise ValueError(f"Duplicate pilot ticker: {ticker}")
        seen.add(ticker)
        source = universe_by_ticker.get(ticker)
        if source is None:
            raise ValueError(f"{ticker} is not present in the live app universe.")
        expected = {
            "company": source["Company"].strip(),
            "category_universe": source["Category_Universe"].strip(),
            "country": source["Country"].strip(),
        }
        for field, value in expected.items():
            if row[field].strip() != value:
                raise ValueError(
                    f"{ticker} has mismatched {field}: pilot={row[field]!r}, universe={value!r}"
                )
        if expected["country"] != "United States":
            raise ValueError(f"{ticker} is not a US company in the live app universe.")
        validated.append(row)
    return validated


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", default="research/HISTORICAL_TRACK_RECORD_PILOT.csv")
    parser.add_argument("--universe", default="retail_company_scores.csv")
    args = parser.parse_args()
    rows = validate_pilot(args.pilot, args.universe)
    categories = sorted({row["category_universe"] for row in rows})
    print(f"Validated {len(rows)} pilot companies across {len(categories)} retail categories.")
    for row in rows:
        print(f"{row['ticker']}: {row['company']} [{row['category_universe']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
