#!/usr/bin/env python3
"""Build a historical SEC retail-filer universe from Notre Dame 10-X headers.

Input is the public CSV linked from the University of Notre Dame Software
Repository for Accounting and Finance. It records filing-level SEC header data
from 1993-2025, including historical SIC and CIK information.

This produces candidate issuer/filing records only. It does not establish
historical ticker symbols, exchange listing intervals, or price coverage.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

# SEC retail SIC families: building materials, general merchandise, food,
# automotive, apparel, home furnishings, and miscellaneous retail.
# SIC 5800-5899 (eating/drinking places) is deliberately excluded.
RETAIL_SIC_RANGES = ((5200, 5799), (5900, 5999))

# Notre Dame documents several historical 10-K variants without a hyphen
# (e.g. 10KSB). Include amendments and transition-year annual reports too.
ANNUAL_FORMS = {
    "10-K", "10-K/A", "10-K405", "10-K405/A",
    "10KSB", "10KSB/A", "10-KSB", "10-KSB/A",
    "10KSB40", "10KSB40/A", "10-KT", "10-KT/A",
    "10KT405", "10KT405/A",
}


def parse_sic(value) -> int | None:
    if pd.isna(value):
        return None
    import re
    match = re.search(r"\b(\d{4})\b", str(value))
    return int(match.group(1)) if match else None


def is_retail_sic(code: int | None) -> bool:
    return code is not None and any(lo <= code <= hi for lo, hi in RETAIL_SIC_RANGES)


def is_annual_form(value) -> bool:
    return str(value).strip().upper() in ANNUAL_FORMS


def filter_retail_annual_headers(frame: pd.DataFrame) -> pd.DataFrame:
    """Filter rows while retaining original fields and adding normalized keys."""
    df = frame.copy()
    df.columns = [str(col).strip().lower() for col in df.columns]

    required = {
        "g_conformed_submission_type",
        "g_filed_as_of_date",
        "g_accession_number",
        "cd_central_index_key",
        "cd_standard_industrial_classification",
        "cd_company_conformed_name",
    }
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"Missing required 10-X header columns: {', '.join(missing)}")

    df = df[df["g_conformed_submission_type"].map(is_annual_form)].copy()
    df["sic_code"] = df["cd_standard_industrial_classification"].map(parse_sic)
    df = df[df["sic_code"].map(is_retail_sic)].copy()
    df["issuer_cik"] = (
        df["cd_central_index_key"].fillna("").astype(str)
        .str.replace(r"\.0$", "", regex=True).str.zfill(10)
    )
    df["filing_date"] = (
        df["g_filed_as_of_date"].fillna("").astype(str)
        .str.replace(r"\.0$", "", regex=True)
    )
    df["accession_number"] = df["g_accession_number"].fillna("").astype(str)
    df = df[df["issuer_cik"].str.fullmatch(r"\d{10}") & df["filing_date"].str.fullmatch(r"\d{8}")]
    return df.drop_duplicates(["issuer_cik", "accession_number", "filing_date"])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path, help="Downloaded Notre Dame 10-X Header Data CSV")
    parser.add_argument("--output", type=Path, default=Path("research/sec_retail_annual_filings.csv"))
    parser.add_argument("--chunksize", type=int, default=100_000)
    args = parser.parse_args()

    if not args.input_csv.is_file():
        parser.error(f"Input file does not exist: {args.input_csv}")

    chunks = []
    for chunk in pd.read_csv(args.input_csv, dtype=str, chunksize=args.chunksize, low_memory=False):
        filtered = filter_retail_annual_headers(chunk)
        if not filtered.empty:
            chunks.append(filtered)

    if chunks:
        result = pd.concat(chunks, ignore_index=True)
        result = result.drop_duplicates(["issuer_cik", "accession_number", "filing_date"])
        result = result.sort_values(["issuer_cik", "filing_date", "accession_number"])
    else:
        result = pd.DataFrame()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False)
    issuers = result["issuer_cik"].nunique() if not result.empty else 0
    print(f"Saved {len(result):,} retail annual filing rows for {issuers:,} distinct CIKs.")
    print("This is a SIC-based historical filing universe, not yet a ticker/price universe.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
