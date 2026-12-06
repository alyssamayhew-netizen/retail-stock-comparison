#!/usr/bin/env python3
"""Build a dated issuer/filing inventory from a local SEC master.idx file.

SEC master indexes contain CIK, company name, form, filing date, and filing
path. They do not contain ticker symbols or historical industry classifications.
This utility creates a reproducible filing inventory; it does not by itself
identify a complete historical retail universe.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path
from urllib.request import Request, urlopen

ANNUAL_FORMS = {"10-K", "20-F", "40-F"}


def parse_master_index(text: str, forms: set[str] | None = None) -> list[dict[str, str]]:
    allowed = forms or ANNUAL_FORMS
    rows: list[dict[str, str]] = []
    header_seen = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("CIK|Company Name|Form Type|Date Filed|Filename"):
            header_seen = True
            continue
        if not header_seen or line.startswith("-----"):
            continue
        parts = line.split("|")
        if len(parts) != 5:
            continue
        cik, company, form, filed, filename = parts
        if form not in allowed:
            continue
        if len(cik) == 0 or not cik.isdigit():
            continue
        rows.append({
            "cik": cik.zfill(10),
            "company": company,
            "form": form,
            "filed": filed,
            "filename": filename,
        })
    return rows


def download_index(url: str, user_agent: str) -> str:
    request = Request(url, headers={"User-Agent": user_agent})
    with urlopen(request, timeout=60) as response:
        return response.read().decode("latin-1")


def main() -> int:
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="Local SEC master.idx file")
    source.add_argument("--url", help="SEC master.idx URL")
    parser.add_argument("--output", type=Path, default=Path("research/sec_annual_filings.csv"))
    parser.add_argument("--user-agent", default="", help="Required when downloading from SEC")
    args = parser.parse_args()

    if args.input:
        content = args.input.read_text(encoding="latin-1")
    else:
        if not args.user_agent or "@" not in args.user_agent:
            parser.error("--user-agent with a contact email is required for SEC downloads")
        content = download_index(args.url, args.user_agent)

    rows = parse_master_index(content)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["cik", "company", "form", "filed", "filename"],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Extracted {len(rows):,} annual filings to {args.output}")
    print("This is a filing inventory, not a ticker history or retail classification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
