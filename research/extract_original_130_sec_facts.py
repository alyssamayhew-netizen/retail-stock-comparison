"""Extract point-in-time SEC Company Facts inputs for the original 130 cohort.

Reads the already-reviewed July 2022 cohort audit and annual coverage panel for
issuer CIKs, then exports eligible annual USD facts as known at each July 1
snapshot. This is an input-extraction stage, not a factor-score engine. The point-in-time share-count candidate supports historical market-cap reconstruction.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import time
from pathlib import Path
from urllib.request import Request, urlopen

try:
    from research.sec_fact_selection import select_asof_facts
except ModuleNotFoundError:  # Direct execution from the research/ script directory.
    from sec_fact_selection import select_asof_facts

SNAPSHOTS = [f"{year}-07-01" for year in range(2022, 2026)]
PILOT_TICKERS = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}
CANDIDATES = {
    "current_assets": ("instant", ["AssetsCurrent"]),
    "current_liabilities": ("instant", ["LiabilitiesCurrent"]),
    "total_assets": ("instant", ["Assets"]),
    "short_term_investments": ("instant", ["ShortTermInvestments"]),
    "minority_interest": ("instant", ["MinorityInterest", "MinorityInterestInSubsidiaries"]),
    "preferred_stock": ("instant", ["PreferredStockValue", "PreferredStockIncludingAdditionalPaidInCapital"]),
    "net_ppe": ("instant", ["PropertyPlantAndEquipmentNet"]),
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
    "shares_outstanding": ("dei_instant", ["EntityCommonStockSharesOutstanding"]),
}

def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def get_json(url: str, user_agent: str) -> dict:
    req = Request(url, headers={"User-Agent": user_agent, "Accept-Encoding": "gzip, deflate"})
    with urlopen(req, timeout=60) as response:
        raw = response.read()
        if raw[:2] == bytes((31, 139)):
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cohort", default="research/POINT_IN_TIME_FILING_DATE_AUDIT.csv")
    p.add_argument("--coverage", default="research/us_152_coverage_audit/US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv")
    p.add_argument("--output", default="research/ORIGINAL_130_SEC_POINT_IN_TIME_FACTS.csv")
    p.add_argument("--user-agent", default=os.environ.get("SEC_USER_AGENT", ""))
    p.add_argument("--delay", type=float, default=0.15)
    args = p.parse_args()
    if not args.user_agent or "@" not in args.user_agent:
        raise ValueError("SEC_USER_AGENT must identify the project and include a monitored contact email.")

    cohort = [r for r in read_csv(Path(args.cohort)) if r.get("cohort") == "original_130"]
    cohort_tickers = {r["ticker"].strip().upper() for r in cohort}
    coverage = read_csv(Path(args.coverage))
    issuers = {}
    for row in coverage:
        ticker = row.get("ticker", "").strip().upper()
        cik = row.get("cik", "").strip().zfill(10)
        if ticker in cohort_tickers and cik.strip("0"):
            issuers[ticker] = {"cik": cik, "sec_name": row.get("sec_name", "")}
    missing = sorted(cohort_tickers - set(issuers) - PILOT_TICKERS)
    pilot_separate = sorted(cohort_tickers & PILOT_TICKERS)
    if missing:
        print("No usable CIK in existing coverage panel for: " + ", ".join(missing))

    cache = {}
    output = []
    for ticker in sorted(issuers):
        cik = issuers[ticker]["cik"]
        if cik not in cache:
            cache[cik] = get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", args.user_agent)
            time.sleep(max(0.0, args.delay))
        facts_root = cache[cik].get("facts", {})
        facts = facts_root.get("us-gaap", {})
        for snapshot in SNAPSHOTS:
            for group, (kind, tags) in CANDIDATES.items():
                chosen_tag = ""
                selected_rows = []
                for tag in tags:
                    source_facts = facts_root.get("dei", {}) if kind == "dei_instant" else facts
                    concept = source_facts.get(tag, {})
                    # DEI shares-outstanding facts use a "shares" unit, not USD.
                    # Preserve their native unit while applying the same filing-date
                    # and instant-period point-in-time filters.
                    if kind == "dei_instant":
                        fact_rows = [
                            fact
                            for unit_rows in concept.get("units", {}).values()
                            for fact in unit_rows
                        ]
                    else:
                        fact_rows = concept.get("units", {}).get("USD", [])
                    eligible = select_asof_facts(fact_rows, snapshot, duration=(kind == "duration"))
                    if eligible:
                        chosen_tag, selected_rows = tag, eligible
                        break
                # Keep four annual observations for duration inputs (needed by
                # four-year CFOA and four-year gross-margin calculations), but
                # only the latest eligible instant for balance-sheet inputs.
                selected_rows = selected_rows[-4:] if kind == "duration" else selected_rows[-1:]
                if not selected_rows:
                    output.append({
                        "ticker": ticker, "cik": cik, "sec_name": issuers[ticker]["sec_name"],
                        "snapshot_date": snapshot, "input_group": group, "selected_tag": "",
                        "value": "", "unit": "USD", "period_start": "", "period_end": "",
                        "filed": "", "form": "", "accession": "", "status": "MISSING_ASOF_FACT",
                    })
                    continue
                for fact in selected_rows:
                    output.append({
                        "ticker": ticker, "cik": cik, "sec_name": issuers[ticker]["sec_name"],
                        "snapshot_date": snapshot, "input_group": group, "selected_tag": chosen_tag,
                        "value": fact.get("val", ""), "unit": fact.get("unit", "USD"),
                        "period_start": fact.get("start", ""), "period_end": fact.get("end", ""),
                        "filed": fact.get("filed", ""), "form": fact.get("form", ""),
                        "accession": fact.get("accn", ""), "status": "CANDIDATE_EXTRACTED_REVIEW_REQUIRED",
                    })
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = list(output[0]) if output else ["ticker"]
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    present = sum(r["status"] == "CANDIDATE_EXTRACTED_REVIEW_REQUIRED" for r in output)
    missing_rows = len(output) - present
    print(json.dumps({
        "non_pilot_issuers_extracted": len(issuers), "non_pilot_expected": len(cohort_tickers - PILOT_TICKERS),
        "pilot_tickers_handled_in_separate_harmonized_dataset": pilot_separate,
        "missing_non_pilot_cik_tickers": missing, "snapshots": SNAPSHOTS,
        "candidate_fact_rows": present, "missing_input_rows": missing_rows,
        "output": str(out),
        "warning": "Candidate facts are not formula-approved; inspect values, tags, filing context, units and fiscal periods before scoring."
    }, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
