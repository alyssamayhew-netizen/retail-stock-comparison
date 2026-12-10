"""Parse one SEC extracted XBRL instance locally for annual point-in-time research.

No network calls are made. Filing availability is supplied separately from the
manifest so a fiscal period end is never mistaken for its public availability date.
"""
from __future__ import annotations

import argparse
import csv
import json
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

NS = {
    "xbrli": "http://www.xbrl.org/2003/instance",
    "xbrldi": "http://xbrl.org/2006/xbrldi",
}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_date(value: str) -> date:
    return date.fromisoformat(value)


def context_period(context: ET.Element) -> tuple[str, str, str]:
    period = context.find("xbrli:period", NS)
    if period is None:
        return "", "", ""
    instant = period.findtext("xbrli:instant", default="", namespaces=NS)
    start = period.findtext("xbrli:startDate", default="", namespaces=NS)
    end = period.findtext("xbrli:endDate", default="", namespaces=NS)
    if instant:
        return "instant", "", instant
    if start and end:
        return "duration", start, end
    return "", "", ""


def has_dimensions(context: ET.Element) -> bool:
    return (context.find(".//xbrldi:explicitMember", NS) is not None
            or context.find(".//xbrldi:typedMember", NS) is not None)


def parse_instance(path: str | Path, ticker: str, filing_date: str,
                   accepted_datetime: str = "", accession_number: str = "") -> list[dict]:
    """Extract standard US-GAAP numeric facts with their XBRL contexts."""
    root = ET.parse(path).getroot()
    contexts = {}
    for context in root.findall("xbrli:context", NS):
        kind, start, end = context_period(context)
        contexts[context.attrib.get("id", "")] = {
            "period_kind": kind, "period_start": start, "period_end": end,
            "has_dimensions": has_dimensions(context),
        }
    units = {}
    for unit in root.findall("xbrli:unit", NS):
        unit_id = unit.attrib.get("id", "")
        measures = [(m.text or "").split(":")[-1]
                    for m in unit.findall(".//xbrli:measure", NS)]
        units[unit_id] = "*".join(measures)

    rows = []
    parse_date(filing_date)  # Validate manifest date before parsing facts.
    for fact in root.iter():
        tag = fact.tag
        if not tag.startswith("{http://fasb.org/us-gaap/"):
            continue
        context_ref = fact.attrib.get("contextRef", "")
        context = contexts.get(context_ref)
        if not context or context["has_dimensions"]:
            continue
        unit = units.get(fact.attrib.get("unitRef", ""), "")
        if unit not in {"USD", "shares", "USD-per-shares", "pure"}:
            continue
        raw = (fact.text or "").strip()
        if not raw:
            continue
        try:
            number = float(raw.replace(",", ""))
        except ValueError:
            continue
        period_end = context["period_end"]
        if not period_end:
            continue
        duration_days = ""
        annual_duration = False
        if context["period_kind"] == "duration":
            duration_days = (parse_date(period_end) -
                             parse_date(context["period_start"])).days
            # Covers 52- and 53-week fiscal years without accepting quarters.
            annual_duration = 350 <= duration_days <= 380
        rows.append({
            "ticker": ticker.upper(), "filing_date": filing_date,
            "accepted_datetime": accepted_datetime, "accession_number": accession_number,
            "tag": local_name(tag), "namespace": tag[1:].split("}", 1)[0],
            "context_ref": context_ref, "period_kind": context["period_kind"],
            "period_start": context["period_start"], "period_end": period_end,
            "duration_days": duration_days, "annual_duration": annual_duration,
            "unit": unit, "raw_value": raw, "numeric_value": number,
            "scale": fact.attrib.get("scale", ""), "sign": fact.attrib.get("sign", ""),
            "decimals": fact.attrib.get("decimals", ""),
            "is_nil": fact.attrib.get(
                "{http://www.w3.org/2001/XMLSchema-instance}nil", "false"
            ).lower() == "true",
        })
    return rows


def select_asof(rows: list[dict], snapshot: str, period_kind: str) -> list[dict]:
    """Keep eligible annual durations or instants known by the snapshot date."""
    cutoff = parse_date(snapshot)
    selected = []
    for row in rows:
        if parse_date(row["filing_date"]) > cutoff:
            continue
        if parse_date(row["period_end"]) > cutoff or row["is_nil"]:
            continue
        if row["period_kind"] != period_kind:
            continue
        if period_kind == "duration" and not row["annual_duration"]:
            continue
        selected.append(row)
    return selected


def write_rows(path: str | Path, rows: list[dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xml", required=True)
    parser.add_argument("--ticker", required=True)
    parser.add_argument("--filing-date", required=True)
    parser.add_argument("--accepted", default="")
    parser.add_argument("--accession", default="")
    parser.add_argument("--snapshot", default="2025-07-01")
    parser.add_argument("--output", default="research/sec_individual_xbrl_facts.csv")
    args = parser.parse_args()
    rows = parse_instance(args.xml, args.ticker, args.filing_date,
                           args.accepted, args.accession)
    eligible = [r for r in rows
                if r["filing_date"] <= args.snapshot and r["period_end"] <= args.snapshot]
    write_rows(args.output, eligible)
    print(json.dumps({
        "ticker": args.ticker.upper(), "facts_parsed": len(rows),
        "facts_available_by_snapshot": len(eligible), "output": args.output
    }, indent=2))


if __name__ == "__main__":
    main()
