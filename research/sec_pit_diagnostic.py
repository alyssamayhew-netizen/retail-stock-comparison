#!/usr/bin/env python3
"""
SEC XBRL coverage diagnostic for the Retail Stock Shop backtest.

This is a research utility, not the backtest engine. It checks whether selected
SEC Company Facts tags exist for a small issuer sample and preserves filing dates
so later work can enforce point-in-time availability.

Example:
  export SEC_USER_AGENT="Your Name your.email@example.com"
  python research/sec_pit_diagnostic.py

No third-party packages are required.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from datetime import date
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

COMPANIES = {
    "WMT": ("0000104169", "Walmart Inc."),
    "TGT": ("0000027419", "Target Corporation"),
    "COST": ("0000909832", "Costco Wholesale Corporation"),
}

# These are candidate standard taxonomy tags, not assumed equivalents.
# The report deliberately records every available candidate for review.
CONCEPT_CANDIDATES = {
    "current_assets": ["AssetsCurrent"],
    "current_liabilities": ["LiabilitiesCurrent"],
    "total_assets": ["Assets"],
    "net_income": ["NetIncomeLoss", "ProfitLoss"],
    "operating_cash_flow": ["NetCashProvidedByUsedInOperatingActivities"],
    "capital_expenditures": [
        "PaymentsToAcquirePropertyPlantAndEquipment",
        "PaymentsToAcquireProductiveAssets",
    ],
    "retained_earnings": ["RetainedEarningsAccumulatedDeficit"],
    "stockholders_equity": [
        "StockholdersEquity",
        "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
    ],
    "cash_and_short_term_investments": [
        "CashAndCashEquivalentsAtCarryingValue",
        "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
        "ShortTermInvestments",
    ],
    "gross_profit": ["GrossProfit"],
    "revenue": [
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "Revenues",
        "SalesRevenueNet",
    ],
    "operating_income_ebit_proxy": ["OperatingIncomeLoss"],
    "total_liabilities": ["Liabilities"],
    "current_debt": ["ShortTermBorrowings", "LongTermDebtCurrent"],
    "long_term_debt": ["LongTermDebtNoncurrent", "LongTermDebt"],
}

ANNUAL_FORMS = {"10-K", "20-F", "40-F"}


def fetch_company_facts(cik: str, user_agent: str) -> dict:
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
    request = Request(
        url,
        headers={
            "User-Agent": user_agent,
            "Accept-Encoding": "gzip, deflate",
            "Host": "data.sec.gov",
        },
    )
    with urlopen(request, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def collect_candidate_facts(facts: dict, cutoff: date) -> list[dict]:
    rows = []
    taxonomies = facts.get("facts", {})
    for concept_group, candidates in CONCEPT_CANDIDATES.items():
        for taxonomy, concepts in taxonomies.items():
            for tag in candidates:
                definition = concepts.get(tag)
                if not definition:
                    continue
                for unit, observations in definition.get("units", {}).items():
                    for item in observations:
                        filed = item.get("filed")
                        form = item.get("form")
                        if not filed or filed > cutoff.isoformat():
                            continue
                        if form not in ANNUAL_FORMS:
                            continue
                        rows.append({
                            "concept_group": concept_group,
                            "taxonomy": taxonomy,
                            "tag": tag,
                            "unit": unit,
                            "value": item.get("val"),
                            "start": item.get("start", ""),
                            "end": item.get("end", ""),
                            "filed": filed,
                            "form": form,
                            "accession": item.get("accn", ""),
                            "fy": item.get("fy", ""),
                            "fp": item.get("fp", ""),
                        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--as-of", default=date.today().isoformat(),
                        help="Only include facts filed on/before this date (YYYY-MM-DD).")
    parser.add_argument("--output", default="research/sec_pit_diagnostic")
    parser.add_argument("--delay", type=float, default=0.15,
                        help="Pause between SEC requests; default 0.15 seconds.")
    args = parser.parse_args()

    try:
        cutoff = date.fromisoformat(args.as_of)
    except ValueError:
        parser.error("--as-of must be YYYY-MM-DD")

    user_agent = os.environ.get("SEC_USER_AGENT", "").strip()
    if not user_agent or "@" not in user_agent:
        print("Set SEC_USER_AGENT to an identifying name and email before running.", file=sys.stderr)
        return 2

    output_base = Path(args.output)
    output_base.parent.mkdir(parents=True, exist_ok=True)
    all_rows = []
    summary = []

    for index, (ticker, (cik, company)) in enumerate(COMPANIES.items()):
        if index:
            time.sleep(max(0.0, args.delay))
        print(f"Checking {ticker} ({company})...")
        try:
            facts = fetch_company_facts(cik, user_agent)
            rows = collect_candidate_facts(facts, cutoff)
            for row in rows:
                row.update({"ticker": ticker, "cik": cik, "company": company})
            all_rows.extend(rows)

            for group, candidates in CONCEPT_CANDIDATES.items():
                group_rows = [r for r in rows if r["concept_group"] == group]
                tags_found = sorted({r["tag"] for r in group_rows})
                summary.append({
                    "ticker": ticker,
                    "cik": cik,
                    "company": company,
                    "as_of": cutoff.isoformat(),
                    "concept_group": group,
                    "candidate_tags_found": ";".join(tags_found),
                    "annual_fact_rows": len(group_rows),
                    "latest_filing_date": max((r["filed"] for r in group_rows), default=""),
                    "latest_period_end": max((r["end"] for r in group_rows if r["end"]), default=""),
                })
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"  ERROR: {exc}", file=sys.stderr)
            summary.append({
                "ticker": ticker, "cik": cik, "company": company,
                "as_of": cutoff.isoformat(), "concept_group": "REQUEST_ERROR",
                "candidate_tags_found": "", "annual_fact_rows": 0,
                "latest_filing_date": "", "latest_period_end": "",
            })

    facts_path = output_base.with_name(output_base.name + "_facts.csv")
    summary_path = output_base.with_name(output_base.name + "_summary.csv")
    if all_rows:
        with facts_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(all_rows[0]))
            writer.writeheader()
            writer.writerows(all_rows)
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)

    print(f"\nWrote {summary_path}")
    if all_rows:
        print(f"Wrote {facts_path}")
    print("Review the raw facts and filing dates before treating any tag as formula-ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
