"""Parse downloaded SEC Financial Statement Data Set ZIPs without API calls.

The user downloads quarterly ZIP files in a browser; this module reads local
archives only. It never contacts SEC endpoints or needs a User-Agent/email.
It is a coverage diagnostic, not a formula engine or backtest.
"""
from __future__ import annotations

import argparse
import csv
import io
import re
import zipfile
from collections import defaultdict
from pathlib import Path

ANNUAL_FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"}
SNAPSHOTS = [f"{year}-07-01" for year in range(2018, 2026)]

# Candidate order is explicit. These are coverage candidates, not assertions
# that each tag is interchangeable with the live app's Yahoo-derived input.
CANDIDATES = {
    "current_assets": ("instant", ["AssetsCurrent"]),
    "current_liabilities": ("instant", ["LiabilitiesCurrent"]),
    "total_assets": ("instant", ["Assets"]),
    "net_income": ("duration", ["NetIncomeLoss", "ProfitLoss"]),
    "operating_cash_flow": ("duration", ["NetCashProvidedByUsedInOperatingActivities"]),
    "capex": ("duration", ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]),
    "retained_earnings": ("instant", ["RetainedEarningsAccumulatedDeficit"]),
    "equity": ("instant", ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"]),
    "cash": ("instant", ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"]),
    "gross_profit": ("duration", ["GrossProfit"]),
    "revenue": ("duration", ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet"]),
    "operating_income_candidate": ("duration", ["OperatingIncomeLoss"]),
    "total_liabilities": ("instant", ["Liabilities"]),
    "current_debt": ("instant", ["ShortTermBorrowings", "LongTermDebtCurrent"]),
    "long_term_debt": ("instant", ["LongTermDebtNoncurrent", "LongTermDebt"]),
}

# Registrant names are matched against exact normalized aliases, not fuzzy
# ticker guesses. Expand aliases only after reviewing a filing's legal name.
DEFAULT_ALIASES = {
    "WMT": ["Walmart Inc."],
    "TGT": ["Target Corporation"],
    "COST": ["Costco Wholesale Corporation"],
    "HD": ["Home Depot, Inc.", "The Home Depot, Inc."],
    "LOW": ["Lowe's Companies, Inc."],
    "AZO": ["AutoZone, Inc."],
}


def normalize_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (value or "").casefold())


def _read_member(archive: zipfile.ZipFile, suffix: str):
    matches = [name for name in archive.namelist() if name.rsplit("/", 1)[-1].upper() == suffix.upper()]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {suffix} member in archive; found {len(matches)}")
    raw = archive.read(matches[0])
    return csv.DictReader(io.TextIOWrapper(io.BytesIO(raw), encoding="utf-8-sig", newline=""), delimiter="\t")


def _submission_matches(name: str, aliases: dict[str, list[str]]) -> list[str]:
    normalized = normalize_name(name)
    return [ticker for ticker, names in aliases.items()
            if normalized in {normalize_name(alias) for alias in names}]


def read_archive(path: str | Path, aliases: dict[str, list[str]] | None = None):
    """Return matched issuer submissions and standard USD numeric facts."""
    aliases = aliases or DEFAULT_ALIASES
    submissions = {}
    ticker_ciks = defaultdict(set)
    with zipfile.ZipFile(path) as archive:
        for row in _read_member(archive, "SUB.TXT"):
            if row.get("form", "") not in ANNUAL_FORMS:
                continue
            ticker_hits = _submission_matches(row.get("name", ""), aliases)
            if not ticker_hits:
                continue
            if len(ticker_hits) > 1:
                raise ValueError(f"Submission name {row.get('name')!r} matches multiple pilot aliases: {ticker_hits}")
            ticker = ticker_hits[0]
            cik = str(row.get("cik", "")).strip().zfill(10)
            ticker_ciks[ticker].add(cik)
            submissions[row["adsh"]] = {
                "ticker": ticker, "cik": cik, "sec_name": row.get("name", ""),
                "form": row.get("form", ""), "filed": row.get("filed", ""),
                "accepted": row.get("accepted", ""), "period": row.get("period", ""),
                "adsh": row["adsh"], "archive": Path(path).name,
            }

        facts = []
        for row in _read_member(archive, "NUM.TXT"):
            submission = submissions.get(row.get("adsh", ""))
            if submission is None:
                continue
            # Standard US-GAAP only; omit custom tags, dimensional facts,
            # co-registrants and non-USD amounts from this first audit.
            version = row.get("version", "")
            if not version.startswith("us-gaap/"):
                continue
            if row.get("uom") != "USD" or row.get("coreg", "").strip():
                continue
            if row.get("segments", "").strip():
                continue
            facts.append({**submission, **row})
    return dict(ticker_ciks), facts


def audit_archives(archive_paths, snapshots=None, aliases=None):
    snapshots = snapshots or SNAPSHOTS
    aliases = aliases or DEFAULT_ALIASES
    all_submissions = {}
    all_facts = []
    mapping_ciks = defaultdict(set)
    for path in archive_paths:
        ciks, facts = read_archive(path, aliases)
        for ticker, values in ciks.items():
            mapping_ciks[ticker].update(values)
        all_facts.extend(facts)

    # Deduplicate exact observations across overlapping/reprocessed archives.
    unique = {}
    for fact in all_facts:
        key = (fact.get("adsh"), fact.get("tag"), fact.get("ddate"),
               fact.get("qtrs"), fact.get("uom"), fact.get("value"))
        unique[key] = fact
    all_facts = list(unique.values())

    mappings = []
    for ticker in aliases:
        ciks = sorted(mapping_ciks.get(ticker, set()))
        mappings.append({
            "ticker": ticker,
            "status": "MATCHED_REVIEW_NAME" if len(ciks) == 1 else
                      "AMBIGUOUS_MULTIPLE_CIK" if ciks else "NO_EXACT_NAME_MATCH",
            "cik": ciks[0] if len(ciks) == 1 else "",
            "matched_ciks": ";".join(ciks),
        })

    coverage = []
    for ticker in aliases:
        issuer_facts = [f for f in all_facts if f["ticker"] == ticker
                        and f.get("form") in ANNUAL_FORMS]
        for snapshot in snapshots:
            for group, (kind, tags) in CANDIDATES.items():
                eligible_by_tag = {}
                for tag in tags:
                    candidates = []
                    for fact in issuer_facts:
                        filed = fact.get("filed", "")
                        end = fact.get("ddate", "")
                        if fact.get("tag") != tag or not filed or filed > snapshot.replace("-", ""):
                            continue
                        if not end or end > snapshot.replace("-", ""):
                            continue
                        try:
                            quarters = int(fact.get("qtrs", ""))
                        except ValueError:
                            continue
                        if (kind == "duration" and quarters != 4) or (kind == "instant" and quarters != 0):
                            continue
                        candidates.append(fact)
                    if candidates:
                        # Prefer the latest available period, then latest filing.
                        eligible_by_tag[tag] = max(
                            candidates, key=lambda f: (f.get("ddate", ""), f.get("filed", ""), f.get("accepted", ""))
                        )
                selected_tag = next((tag for tag in tags if tag in eligible_by_tag), "")
                selected = eligible_by_tag.get(selected_tag, {})
                coverage.append({
                    "ticker": ticker, "snapshot": snapshot, "input_group": group,
                    "period_kind": kind,
                    "candidate_tags_present": ";".join(t for t in tags if t in eligible_by_tag),
                    "selected_tag": selected_tag,
                    "selected_value": selected.get("value", ""),
                    "selected_unit": selected.get("uom", ""),
                    "selected_period_end": selected.get("ddate", ""),
                    "selected_qtrs": selected.get("qtrs", ""),
                    "selected_filed": selected.get("filed", ""),
                    "selected_accepted": selected.get("accepted", ""),
                    "selected_form": selected.get("form", ""),
                    "selected_accession": selected.get("adsh", ""),
                    "selected_archive": selected.get("archive", ""),
                    "selected_taxonomy": "us-gaap" if selected else "",
                    "has_asof_fact": bool(selected),
                })
    return mappings, coverage


def write_csv(path: str | Path, rows: list[dict]):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", help="Downloaded SEC quarterly ZIP files")
    parser.add_argument("--output-dir", default="research/sec_bulk_audit")
    args = parser.parse_args()
    mappings, coverage = audit_archives(args.archives)
    out = Path(args.output_dir)
    write_csv(out / "issuer_mapping.csv", mappings)
    write_csv(out / "fact_coverage.csv", coverage)
    print(f"Archives read: {len(args.archives)}")
    print(f"Issuer mappings: {len(mappings)}")
    print(f"Coverage rows: {len(coverage)}")
    print(f"Output: {out}")


if __name__ == "__main__":
    main()
