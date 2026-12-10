#!/usr/bin/env python3
"""Select one point-in-time annual SEC candidate per company/snapshot/input group.

This is a mechanical first-pass selection, not final accounting validation.
It preserves missing cells and flags stale balance-sheet facts for review.
"""
from pathlib import Path
# Keep the review pipeline independent from the SEC extraction step.
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "ORIGINAL_130_SEC_POINT_IN_TIME_FACTS.csv"
OUTPUT = ROOT / "ORIGINAL_130_SEC_SELECTED_ANNUAL_INPUT_CANDIDATES.csv"
COVERAGE = ROOT / "ORIGINAL_130_SEC_SELECTED_INPUT_COVERAGE.csv"

FLOW = {
    "net_income", "operating_cash_flow", "capex", "gross_profit",
    "revenue", "operating_income_candidate",
}
BALANCE = {
    "current_assets", "current_liabilities", "total_assets", "cash",
    "retained_earnings", "equity", "total_liabilities", "current_debt",
    "long_term_debt", "short_term_investments", "minority_interest",
    "preferred_stock", "net_ppe", "shares_outstanding",
}

def main():
    df = pd.read_csv(SOURCE)
    for col in ("filed", "period_start", "period_end", "snapshot_date"):
        df[col + "_dt"] = pd.to_datetime(df[col], errors="coerce")
    df["duration_days"] = (df.period_end_dt - df.period_start_dt).dt.days
    df["balance_sheet_age_days"] = (df.snapshot_date_dt - df.period_end_dt).dt.days

    # Annual income/cash-flow facts must cover 330–400 days (52/53-week years).
    # Balance-sheet facts are point-in-time and are freshness-checked separately.
    valid = df[
        (df.input_group.isin(FLOW) & df.duration_days.between(330, 400))
        | df.input_group.isin(BALANCE)
    ].copy()
    valid = valid.sort_values(
        ["ticker", "snapshot_date", "input_group", "period_end_dt", "filed_dt", "accession"],
        ascending=[True, True, True, False, False, False],
    )
    selected = valid.drop_duplicates(
        ["ticker", "snapshot_date", "input_group"], keep="first"
    )

    # Complete grid ensures absent annual facts remain visible as missing.
    base = df[["ticker", "cik", "sec_name", "snapshot_date", "input_group"]].drop_duplicates()
    cols = [
        "ticker", "snapshot_date", "input_group", "selected_tag", "value", "unit",
        "period_start", "period_end", "filed", "form", "accession", "status",
        "duration_days", "balance_sheet_age_days",
    ]
    selected = base.merge(selected[cols], on=["ticker", "snapshot_date", "input_group"], how="left")

    # Carry through original missing-as-of status metadata when no eligible candidate exists.
    missing_src = (
        df[df.value.isna()]
        .sort_values(["ticker", "snapshot_date", "input_group", "filed_dt"])
        .drop_duplicates(["ticker", "snapshot_date", "input_group"])
    )
    missing_cols = [
        "ticker", "snapshot_date", "input_group", "selected_tag", "value", "unit",
        "period_start", "period_end", "filed", "form", "accession", "status",
    ]
    missing_grid = base[["ticker", "snapshot_date", "input_group"]].merge(
        missing_src[missing_cols],
        on=["ticker", "snapshot_date", "input_group"],
        how="left",
    )
    for col in missing_cols[3:]:
        selected[col] = selected[col].combine_first(missing_grid[col])

    selected["period_start_dt"] = pd.to_datetime(selected.period_start, errors="coerce")
    selected["period_end_dt"] = pd.to_datetime(selected.period_end, errors="coerce")
    selected["filed_dt"] = pd.to_datetime(selected.filed, errors="coerce")
    selected["snapshot_dt"] = pd.to_datetime(selected.snapshot_date, errors="coerce")
    selected["duration_days"] = (selected.period_end_dt - selected.period_start_dt).dt.days
    selected["balance_sheet_age_days"] = (
        selected.snapshot_dt - selected.period_end_dt
    ).dt.days

    def quality(row):
        if pd.isna(row.value):
            return "MISSING_INPUT_NO_VALID_ASOF_FACT_OR_ANNUAL_PERIOD"
        if row.input_group in BALANCE and pd.notna(row.balance_sheet_age_days):
            if row.balance_sheet_age_days > 550:
                return "STALE_BALANCE_SHEET_OVER_550_DAYS"
            if row.balance_sheet_age_days < 0:
                return "PERIOD_END_AFTER_SNAPSHOT"
        if row.input_group in FLOW:
            if pd.isna(row.duration_days) or not 330 <= row.duration_days <= 400:
                return "NON_ANNUAL_DURATION"
        if pd.notna(row.filed_dt) and row.filed_dt > row.snapshot_dt:
            return "FILED_AFTER_SNAPSHOT"
        return "CANDIDATE_REQUIRES_TAG_AND_ACCOUNTING_REVIEW"

    selected["quality_status"] = selected.apply(quality, axis=1)
    selected["review_status"] = (
        "SEC_COMPANYFACTS_CANDIDATE_NOT_YET_COMPANY_LEVEL_VALIDATED"
    )
    selected = selected.drop(
        columns=["period_start_dt", "period_end_dt", "filed_dt", "snapshot_dt"]
    )
    selected.to_csv(OUTPUT, index=False)
    summary = (
        selected.groupby(["input_group", "quality_status"])
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )
    summary.to_csv(COVERAGE, index=False)

    expected = selected.ticker.nunique() * selected.snapshot_date.nunique() * selected.input_group.nunique()
    print(f"Expected input cells: {expected}; output rows: {len(selected)}")
    print(f"Tickers: {selected.ticker.nunique()}; snapshots: {selected.snapshot_date.nunique()}")
    print(selected.quality_status.value_counts().to_string())
    if len(selected) != expected or selected.duplicated(
        ["ticker", "snapshot_date", "input_group"]
    ).any():
        raise SystemExit("Selected candidate grid failed completeness/uniqueness checks.")

if __name__ == "__main__":
    main()
