"""Download official SEC bulk statement archives and run the six-company as-of audit.

Uses public static ZIP files, not the SEC Company Facts API. No account,
API key, or personal email is required. This is an automated coverage audit,
not a formula engine or a validated backtest.
"""
from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path

from sec_bulk_dataset_audit import audit_archives, write_csv

BASE_URL = "https://www.sec.gov/files/dera/data/financial-statement-data-sets"
# 2024 Q1: prior-year annual statements; 2024 Q4: Costco/AutoZone FY2024 filings;
# 2025 Q1/Q2: latest annual filings and point-in-time cutoff support.
ARCHIVES = ("2024q1", "2024q4", "2025q1", "2025q2")
USER_AGENT = "RetailStockResearch/1.0 public SEC dataset downloader"


def download_archive(quarter: str, destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / f"{quarter}.zip"
    if target.exists() and target.stat().st_size > 0:
        return target
    url = f"{BASE_URL}/{quarter}.zip"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=90) as response, target.open("wb") as output:
        if response.status != 200:
            raise RuntimeError(f"SEC download returned HTTP {response.status} for {quarter}")
        while chunk := response.read(1024 * 1024):
            output.write(chunk)
    if target.stat().st_size < 10_000:
        target.unlink(missing_ok=True)
        raise RuntimeError(f"SEC archive {quarter} is unexpectedly small")
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download-dir", default="research/sec_bulk_downloads")
    parser.add_argument("--output-dir", default="research/sec_bulk_pilot_output")
    parser.add_argument("--offline", action="store_true", help="Use existing ZIPs only")
    args = parser.parse_args()
    download_dir = Path(args.download_dir)
    if args.offline:
        archives = [download_dir / f"{quarter}.zip" for quarter in ARCHIVES]
        missing = [str(path) for path in archives if not path.is_file()]
        if missing:
            raise FileNotFoundError("Missing required SEC archives: " + ", ".join(missing))
    else:
        archives = [download_archive(q, download_dir) for q in ARCHIVES]

    mappings, coverage = audit_archives(archives, snapshots=["2025-07-01"])
    output = Path(args.output_dir)
    write_csv(output / "issuer_mapping.csv", mappings)
    write_csv(output / "fact_coverage.csv", coverage)
    matched = sum(row["status"] == "MATCHED_REVIEW_NAME" for row in mappings)
    covered = sum(bool(row["has_asof_fact"]) for row in coverage)
    print(f"Downloaded/read SEC archives: {len(archives)}")
    print(f"Exact issuer matches: {matched}/{len(mappings)}")
    print(f"As-of candidate facts present: {covered}/{len(coverage)}")
    print(f"Audit output: {output}")


if __name__ == "__main__":
    main()
