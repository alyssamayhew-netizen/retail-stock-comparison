"""Conservative dated ticker-to-SEC-CIK identity bridge.

Mappings must be sourced from dated security/issuer evidence. This module does
not guess identities from company names, current SEC ticker files, or price
history. Provider suffixes (including -DELISTED) are preserved literally.
"""
from __future__ import annotations

import pandas as pd


REQUIRED = {"ticker", "cik", "valid_from", "valid_to", "source", "source_reference"}


def prepare_identity_map(frame: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing identity-map columns: {sorted(missing)}")

    data = frame.loc[:, sorted(REQUIRED)].copy()
    data["ticker"] = data["ticker"].astype("string").str.strip().str.upper()
    if data["ticker"].isna().any() or data["ticker"].eq("").any():
        raise ValueError("Ticker values must be present and nonblank.")

    cik_text = data["cik"].astype("string").str.strip().str.replace(r"\.0$", "", regex=True)
    if cik_text.isna().any() or not cik_text.str.fullmatch(r"\d{1,10}").all():
        raise ValueError("CIKs must contain 1 to 10 digits.")
    data["cik"] = cik_text.str.zfill(10)

    data["valid_from"] = pd.to_datetime(data["valid_from"], errors="coerce").dt.normalize()
    data["valid_to"] = pd.to_datetime(data["valid_to"], errors="coerce").dt.normalize()
    if data["valid_from"].isna().any():
        raise ValueError("Every mapping requires a valid valid_from date.")
    if (data["valid_to"].notna() & (data["valid_to"] < data["valid_from"])).any():
        raise ValueError("valid_to cannot precede valid_from.")

    for column in ("source", "source_reference"):
        data[column] = data[column].astype("string").str.strip()
        if data[column].isna().any() or data[column].eq("").any():
            raise ValueError(f"Every mapping requires a nonblank {column}.")

    data = data.sort_values(["ticker", "valid_from", "valid_to", "cik"], na_position="last")
    for ticker, group in data.groupby("ticker", sort=False):
        previous_end = None
        previous_row = None
        for row in group.itertuples(index=False):
            start, end = row.valid_from, row.valid_to
            if previous_row is not None and (
                previous_end is None or start <= previous_end
            ):
                raise ValueError(
                    f"Overlapping identity windows for ticker {ticker}: "
                    f"{previous_row.cik} and {row.cik}."
                )
            previous_end, previous_row = end, row
    return data.reset_index(drop=True)


def resolve_ticker(
    identity_map: pd.DataFrame, ticker: str, as_of_date
) -> dict | None:
    """Return the sole dated identity for ticker at as_of_date, else None."""
    date = pd.Timestamp(as_of_date).normalize()
    symbol = str(ticker).strip().upper()
    matches = identity_map[
        (identity_map["ticker"] == symbol)
        & (identity_map["valid_from"] <= date)
        & (identity_map["valid_to"].isna() | (identity_map["valid_to"] >= date))
    ]
    if len(matches) > 1:
        raise ValueError(f"Ambiguous identity for {symbol} on {date.date()}.")
    if matches.empty:
        return None
    row = matches.iloc[0]
    return {
        "ticker": row["ticker"],
        "cik": row["cik"],
        "valid_from": row["valid_from"],
        "valid_to": row["valid_to"],
        "source": row["source"],
        "source_reference": row["source_reference"],
    }
