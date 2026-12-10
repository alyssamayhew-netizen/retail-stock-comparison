"""Audit SEC XBRL input coverage for the fixed historical pilot.

Network access is opt-in at runtime and uses SEC's public, no-key endpoints.
The script maps current pilot tickers to current SEC CIKs, then checks whether
candidate standard-taxonomy facts exist and were filed by each historical
July 1 snapshot. It does NOT calculate scores or claim tag equivalence.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import time
from pathlib import Path
from urllib.request import Request, urlopen

from research.sec_fact_selection import select_asof_facts

TICKER_MAP_URL = "https://www.sec.gov/files/company_tickers_exchange.json"
FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"

# Each candidate remains visible in the output. Never silently combine tags.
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
SNAPSHOTS = [f"{year}-07-01" for year in range(2018, 2026)]


def _get_json(url: str, user_agent: str) -> dict:
    req = Request(url, headers={"User-Agent": user_agent, "Accept-Encoding": "gzip, deflate"})
    with urlopen(req, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def parse_sec_ticker_map(payload: dict) -> dict[str, dict]:
    fields = payload.get("fields", [])
    data = payload.get("data", [])
    positions = {name: fields.index(name) for name in ("cik", "name", "ticker", "exchange") if name in fields}
    if set(positions) != {"cik", "name", "ticker", "exchange"}:
        raise ValueError("SEC ticker map does not contain expected fields.")
    result = {}
    for row in data:
        ticker = str(row[positions["ticker"]]).strip().upper()
        if not ticker:
            continue
        if ticker in result:
            raise ValueError(f"SEC ticker map contains duplicate ticker {ticker!r}; refusing ambiguous issuer mapping.")
        result[ticker] = {
            "cik": str(row[positions["cik"]]).zfill(10),
            "sec_name": str(row[positions["name"]]).strip(),
            "exchange": str(row[positions["exchange"]]).strip(),
        }
    return result


def get_candidate_fact_rows(companyfacts: dict, tag: str) -> list[dict]:
    found = []
    # These candidates are standard US-GAAP concepts. Do not accidentally
    # treat DEI or issuer-specific extension facts as interchangeable inputs.
    concepts = companyfacts.get("facts", {}).get("us-gaap", {})
    for taxonomy in ("us-gaap",):
        concept = concepts.get(tag)
        if not concept:
            continue
        for unit, rows in concept.get("units", {}).items():
            for row in rows:
                item = dict(row)
                item["unit"] = unit
                item["taxonomy"] = taxonomy
                item["tag"] = tag
                found.append(item)
    return found


def audit_company(ticker: str, mapping: dict, companyfacts: dict) -> list[dict]:
    output = []
    for snapshot in SNAPSHOTS:
        for group, (period_kind, tags) in CANDIDATES.items():
            candidates_found = []
            selected = []
            for tag in tags:
                rows = get_candidate_fact_rows(companyfacts, tag)
                if rows:
                    candidates_found.append(tag)
                # All candidate financial statement inputs are expected in USD.
                # Ignore any alternate units rather than selecting one arbitrarily.
                rows = [fact for fact in rows if fact.get("unit") == "USD"]
                picked = select_asof_facts(rows, snapshot, duration=(period_kind == "duration"))
                if picked:
                    selected.append((tag, picked[-1]))
            # Candidate order is an explicit preference order. Use the first
            # eligible candidate; never let a later fallback silently override it.
            best = selected[0] if selected else (None, None)
            output.append({
                "ticker": ticker,
                "cik": mapping["cik"],
                "sec_name": mapping["sec_name"],
                "exchange": mapping["exchange"],
                "snapshot": snapshot,
                "input_group": group,
                "period_kind": period_kind,
                "candidate_tags_present": ";".join(candidates_found),
                "selected_tag": best[0] or "",
                "selected_filed": best[1].get("filed", "") if best[1] else "",
                "selected_period_start": best[1].get("start", "") if best[1] else "",
                "selected_period_end": best[1].get("end", "") if best[1] else "",
                "selected_accession": best[1].get("accn", "") if best[1] else "",
                "selected_unit": best[1].get("unit", "") if best[1] else "",
                "selected_value": best[1].get("val", "") if best[1] else "",
                "selected_taxonomy": best[1].get("taxonomy", "") if best[1] else "",
                "has_asof_fact": bool(best[1]),
            })
    return output


def run_audit(pilot_path: str | Path, user_agent: str, output_dir: str | Path,
              delay: float = 0.15) -> tuple[list[dict], list[dict]]:
    if not user_agent or "@" not in user_agent:
        raise ValueError("Provide an identifying SEC User-Agent containing a contact email.")
    pilot = list(csv.DictReader(Path(pilot_path).open(encoding="utf-8-sig", newline="")))
    ticker_map = parse_sec_ticker_map(_get_json(TICKER_MAP_URL, user_agent))
    mappings, coverage = [], []
    cache = {}
    for index, row in enumerate(pilot):
        ticker = row["ticker"].strip().upper()
        mapping = ticker_map.get(ticker)
        if mapping is None:
            mappings.append({"ticker": ticker, "status": "UNMATCHED_CURRENT_SEC_TICKER", "cik": "", "sec_name": "", "exchange": ""})
            continue
        mappings.append({"ticker": ticker, "status": "MATCHED_REVIEW_NAME", **mapping})
        cik = mapping["cik"]
        if cik not in cache:
            if index:
                time.sleep(max(0.0, delay))
            cache[cik] = _get_json(FACTS_URL.format(cik=cik), user_agent)
        coverage.extend(audit_company(ticker, mapping, cache[cik]))

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    for filename, rows in (("sec_pilot_issuer_mapping.csv", mappings), ("sec_pilot_fact_coverage.csv", coverage)):
        if rows:
            with (out / filename).open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
    return mappings, coverage


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", default="research/HISTORICAL_TRACK_RECORD_PILOT.csv")
    parser.add_argument("--output-dir", default="research/sec_pilot_audit")
    parser.add_argument("--user-agent", default=os.environ.get("SEC_USER_AGENT", ""))
    parser.add_argument("--delay", type=float, default=0.15)
    args = parser.parse_args()
    mappings, coverage = run_audit(args.pilot, args.user_agent, args.output_dir, args.delay)
    matched = sum(row["status"] == "MATCHED_REVIEW_NAME" for row in mappings)
    print(f"Current SEC ticker matches: {matched}/{len(mappings)}")
    print(f"Snapshot/input coverage rows: {len(coverage)}")
    print(f"Output: {args.output_dir}")
    print("Review issuer names and candidate tags before using any value in a formula.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
