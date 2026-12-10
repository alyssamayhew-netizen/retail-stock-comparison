"""Select conservative annual SEC XBRL facts for retrospective snapshots.

This module does not calculate stock scores. It selects only facts filed on or
before the requested snapshot, with annual-duration or balance-sheet-instant
period rules, and preserves source metadata for review.
"""
from __future__ import annotations

from datetime import date, datetime
from typing import Iterable

ANNUAL_FORMS = {"10-K", "20-F", "40-F"}
MIN_ANNUAL_DAYS = 330
MAX_ANNUAL_DAYS = 400


def _as_date(value: str | date | None) -> date | None:
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def select_asof_facts(
    facts: Iterable[dict],
    cutoff: str | date,
    *,
    duration: bool,
) -> list[dict]:
    """Return one latest-filed annual fact per period end and unit.

    Duration facts must span 330-400 days. Instant facts must have no start
    date. Both must be from annual forms and filed/ended on or before cutoff.
    When a period was amended/restated, only the latest version filed by cutoff
    is selected. Facts from future filings are never eligible.
    """
    cutoff_date = _as_date(cutoff)
    if cutoff_date is None:
        raise ValueError("cutoff must be an ISO date or date object")

    eligible: list[dict] = []
    for original in facts:
        row = dict(original)
        filed = _as_date(row.get("filed"))
        end = _as_date(row.get("end"))
        start = _as_date(row.get("start"))
        if filed is None or end is None or filed > cutoff_date or end > cutoff_date:
            continue
        if row.get("form") not in ANNUAL_FORMS:
            continue
        if duration:
            if start is None:
                continue
            days = (end - start).days
            if not MIN_ANNUAL_DAYS <= days <= MAX_ANNUAL_DAYS:
                continue
        elif start is not None:
            continue
        row["_filed_date"] = filed
        row["_end_date"] = end
        row["_start_date"] = start
        eligible.append(row)

    # Keep the latest version for a given period and unit, as known at cutoff.
    latest: dict[tuple, dict] = {}
    for row in eligible:
        key = (row.get("end"), row.get("unit", ""))
        previous = latest.get(key)
        if previous is None or row["_filed_date"] > previous["_filed_date"]:
            latest[key] = row

    return sorted(latest.values(), key=lambda r: (r["_end_date"], r["_filed_date"]))


def latest_asof_fact(
    facts: Iterable[dict], cutoff: str | date, *, duration: bool
) -> dict | None:
    selected = select_asof_facts(facts, cutoff, duration=duration)
    return selected[-1] if selected else None


def annual_values_for_formula(
    fact_groups: dict[str, Iterable[dict]],
    cutoff: str | date,
    *,
    duration_groups: set[str],
    required_groups: set[str],
) -> dict:
    """Select latest comparable fact for each input group and report gaps."""
    selected = {}
    missing = []
    for group, rows in fact_groups.items():
        fact = latest_asof_fact(
            rows, cutoff, duration=group in duration_groups
        )
        selected[group] = fact
        if group in required_groups and fact is None:
            missing.append(group)
    return {
        "as_of": _as_date(cutoff).isoformat(),
        "selected": selected,
        "missing_required": sorted(missing),
        "complete": not missing,
    }
