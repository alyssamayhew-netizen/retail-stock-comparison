#!/usr/bin/env python3
"""Audit a local MarketParquet daily Parquet file before using it in research.

The free sample is split-adjusted OHLCV, not dividend-adjusted total return.
This tool checks the observed schema and rows; it does not certify vendor
completeness, corporate-action accuracy, or delisting proceeds.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


def audit_frame(frame: pd.DataFrame) -> dict:
    data = frame.copy()
    data.columns = [str(c).strip().lower() for c in data.columns]
    date_col = "date" if "date" in data.columns else (
        "timestamp" if "timestamp" in data.columns else None
    )
    symbol_col = "symbol" if "symbol" in data.columns else None
    close_col = "close" if "close" in data.columns else None

    report = {
        "rows": int(len(data)),
        "columns": list(data.columns),
        "date_column": date_col,
        "symbol_column": symbol_col,
        "close_column": close_col,
        "date_min": None,
        "date_max": None,
        "unique_symbols": None,
        "delisted_suffix_rows": None,
        "duplicate_symbol_date_rows": None,
        "missing_close_rows": None,
        "dividend_field_present": any(
            c in data.columns for c in ("dividend", "dividends", "cash_dividend")
        ),
        "split_field_present": any(
            c in data.columns for c in ("split", "splits", "split_ratio")
        ),
        "return_convention": "split-adjusted close; dividends are not embedded per provider documentation",
        "warnings": [],
    }

    if symbol_col:
        symbols = data[symbol_col].astype("string")
        report["unique_symbols"] = int(symbols.nunique(dropna=True))
        report["delisted_suffix_rows"] = int(
            symbols.str.endswith("-DELISTED", na=False).sum()
        )
    else:
        report["warnings"].append("Missing required symbol column.")

    if date_col:
        dates = pd.to_datetime(data[date_col], errors="coerce")
        if dates.notna().any():
            report["date_min"] = str(dates.min().date())
            report["date_max"] = str(dates.max().date())
        else:
            report["warnings"].append("Date field exists but no values parsed.")
    else:
        report["warnings"].append("Missing date or timestamp column.")

    if symbol_col and date_col:
        report["duplicate_symbol_date_rows"] = int(
            data.duplicated([symbol_col, date_col], keep=False).sum()
        )
    if close_col:
        report["missing_close_rows"] = int(data[close_col].isna().sum())
    else:
        report["warnings"].append("Missing close field.")

    if not report["dividend_field_present"]:
        report["warnings"].append(
            "No dividend column found; total-return calculations need a separate dividend source."
        )
    if not report["split_field_present"]:
        report["warnings"].append(
            "No split column found; split adjustment is asserted by provider documentation, not verified in this file."
        )
    if report["delisted_suffix_rows"] == 0:
        report["warnings"].append(
            "No -DELISTED rows observed in this file; this date may simply have no delisted securities."
        )
    if report["duplicate_symbol_date_rows"]:
        report["warnings"].append("Duplicate symbol/date rows require investigation.")

    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("parquet_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("research/marketparquet_audit.json"))
    args = parser.parse_args()
    if not args.parquet_path.is_file():
        parser.error(f"File does not exist: {args.parquet_path}")
    try:
        frame = pd.read_parquet(args.parquet_path)
    except Exception as exc:
        parser.error(f"Could not read Parquet ({type(exc).__name__}): {exc}")
    report = audit_frame(frame)
    report["file"] = str(args.parquet_path)
    report["file_size_bytes"] = args.parquet_path.stat().st_size
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
