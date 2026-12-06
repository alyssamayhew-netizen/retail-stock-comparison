"""Conservative dated ticker-to-issuer identity bridge.

This module consumes manually/source-verified identity intervals. It never
assumes that a current SEC ticker file is historical evidence, and it refuses
ambiguous overlapping ticker assignments rather than guessing.
"""
from __future__ import annotations

import pandas as pd


REQUIRED = {"ticker", "cik", "valid_from", "valid_to", "evidence_source"}


def normalize_identity_intervals(records: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED.difference(records.columns)
    if missing:
        raise ValueError(f"Missing identity fields: {sorted(missing)}")

    out = records.loc[:, sorted(REQUIRED)].copy()
    out["ticker"] = out["ticker"].astype("string").str.strip().str.upper()
    out["cik"] = out["cik"].astype("string").str.strip().str.replace(
        r"^0*(\d+)$", r"\1", regex=True
    ).str.zfill(10)
    out["valid_from"] = pd.to_datetime(out["valid_from"], errors="coerce").dt.normalize()
    out["valid_to"] = pd.to_datetime(out["valid_to"], errors="coerce").dt.normalize()
    out["evidence_source"] = out["evidence_source"].astype("string").str.strip()

    if out["ticker"].isna().any() or out["ticker"].eq("").any():
        raise ValueError("Identity records contain a blank ticker.")
    if out["cik"].isna().any() or ~out["cik"].str.fullmatch(r"\d{10}").all():
        raise ValueError("CIKs must be numeric and normalize to 10 digits.")
    if out["valid_from"].isna().any() or out["valid_to"].isna().any():
        raise ValueError("Identity intervals require valid start and end dates.")
    if (out["valid_from"] > out["valid_to"]).any():
        raise ValueError("Identity interval start must not follow its end.")
    if out["evidence_source"].isna().any() or out["evidence_source"].eq("").any():
        raise ValueError("Every identity interval requires an evidence source.")

    out = out.sort_values(["ticker", "valid_from", "valid_to", "cik"]).reset_index(drop=True)
    for ticker, group in out.groupby("ticker", sort=False):
        previous_end = None
        previous_cik = None
        for row in group.itertuples(index=False):
            if previous_end is not None and row.valid_from <= previous_end:
                if row.cik != previous_cik:
                    raise ValueError(
                        f"Ticker {ticker} has overlapping assignments to different CIKs."
                    )
                raise ValueError(f"Ticker {ticker} has overlapping or duplicate intervals.")
            previous_end, previous_cik = row.valid_to, row.cik
    return out


def resolve_ticker_at_date(
    intervals: pd.DataFrame, ticker: str, as_of_date
) -> str | None:
    """Return the unique CIK for ticker/date, or None when no interval is known."""
    data = normalize_identity_intervals(intervals)
    date = pd.Timestamp(as_of_date).normalize()
    symbol = str(ticker).strip().upper()
    matches = data[
        (data["ticker"] == symbol)
        & (data["valid_from"] <= date)
        & (data["valid_to"] >= date)
    ]
    if len(matches) > 1:
        raise ValueError(f"Ambiguous identity for {symbol} on {date.date()}.")
    return str(matches.iloc[0]["cik"]) if len(matches) else None
