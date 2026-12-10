#!/usr/bin/env python3
"""Audit a local Wiki Prices Parquet archive before backtest use.

This script reports what is actually present in the file. It does not infer
historical listing status, delisting proceeds, or point-in-time availability.
Requires pandas and a Parquet engine (pyarrow or fastparquet).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


DATE_CANDIDATES = ("date", "timestamp", "datetime")
SYMBOL_CANDIDATES = ("ticker", "symbol", "code")
PRICE_CANDIDATES = ("adj_close", "adjusted_close", "close")
DIVIDEND_CANDIDATES = ("ex-dividend", "dividend", "dividends")
SPLIT_CANDIDATES = ("split_ratio", "splits", "stock_splits")


def first_present(columns: set[str], candidates: tuple[str, ...]) -> str | None:
    return next((name for name in candidates if name in columns), None)


def audit_frame(frame: pd.DataFrame) -> dict:
    columns = {str(col).strip().lower() for col in frame.columns}
    date_col = first_present(columns, DATE_CANDIDATES)
    symbol_col = first_present(columns, SYMBOL_CANDIDATES)
    price_col = first_present(columns, PRICE_CANDIDATES)
    dividend_col = first_present(columns, DIVIDEND_CANDIDATES)
    split_col = first_present(columns, SPLIT_CANDIDATES)

    # Normalize only for reporting; preserve the source file unchanged.
    normalized = frame.copy()
    normalized.columns = [str(col).strip().lower() for col in normalized.columns]
    report = {
        "rows": int(len(normalized)),
        "columns": list(normalized.columns),
        "date_column": date_col,
        "symbol_column": symbol_col,
        "adjusted_or_close_column": price_col,
        "dividend_column": dividend_col,
        "split_column": split_col,
        "unique_symbols": None,
        "date_min": None,
        "date_max": None,
        "duplicate_symbol_date_rows": None,
        "missing_price_rows": None,
        "corporate_action_fields_present": bool(dividend_col and split_col),
        "warnings": [],
    }

    if symbol_col:
        report["unique_symbols"] = int(normalized[symbol_col].nunique(dropna=True))
    else:
        report["warnings"].append("No recognizable ticker/symbol column.")
    if date_col:
        dates = pd.to_datetime(normalized[date_col], errors="coerce")
        if dates.notna().any():
            report["date_min"] = str(dates.min().date())
            report["date_max"] = str(dates.max().date())
        else:
            report["warnings"].append("Date column exists but could not be parsed.")
    else:
        report["warnings"].append("No recognizable date column.")
    if symbol_col and date_col:
        report["duplicate_symbol_date_rows"] = int(
            normalized.duplicated([symbol_col, date_col], keep=False).sum()
        )
    if price_col:
        report["missing_price_rows"] = int(normalized[price_col].isna().sum())
    else:
        report["warnings"].append("No recognizable close/adjusted-close column.")
    if not dividend_col:
        report["warnings"].append("No recognizable dividend field; total-return treatment is unverified.")
    if not split_col:
        report["warnings"].append("No recognizable split field; split treatment is unverified.")
    if price_col and price_col not in ("adj_close", "adjusted_close"):
        report["warnings"].append("Only a plain close field was found; do not assume it is adjusted.")

    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("parquet_path", type=Path, help="Path to the downloaded Wiki Prices Parquet file.")
    parser.add_argument("--output", type=Path, default=Path("research/wiki_prices_audit.json"))
    args = parser.parse_args()

    if not args.parquet_path.is_file():
        parser.error(f"File does not exist: {args.parquet_path}")

    try:
        frame = pd.read_parquet(args.parquet_path)
    except Exception as exc:
        parser.error(f"Could not read Parquet file ({type(exc).__name__}): {exc}")

    report = audit_frame(frame)
    report["file"] = str(args.parquet_path)
    report["file_size_bytes"] = args.parquet_path.stat().st_size
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"\nAudit report saved to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
