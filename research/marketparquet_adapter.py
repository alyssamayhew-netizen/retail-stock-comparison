"""Normalize MarketParquet daily files for price-only pipeline smoke tests.

Output intentionally uses split_adjusted_close, not adjusted_close: the source
documents split adjustment but does not embed dividends. Do not feed this into
a total-return backtest without a separately validated dividend treatment.
"""
from __future__ import annotations

import pandas as pd


def normalize_daily_prices(frames: list[pd.DataFrame]) -> pd.DataFrame:
    if not frames:
        raise ValueError("At least one daily price frame is required.")

    normalized = []
    for frame in frames:
        data = frame.copy()
        data.columns = [str(c).strip().lower() for c in data.columns]
        date_col = "date" if "date" in data.columns else (
            "timestamp" if "timestamp" in data.columns else None
        )
        required = {"symbol", "close"}
        missing = required.difference(data.columns)
        if date_col is None:
            missing.add("date or timestamp")
        if missing:
            raise ValueError(f"Missing required MarketParquet columns: {sorted(missing)}")

        if "asset_type" in data.columns:
            data = data[data["asset_type"].astype("string").str.casefold() == "stock"].copy()

        dates = pd.to_datetime(data[date_col], errors="coerce").dt.normalize()
        if dates.isna().any():
            raise ValueError("Unparseable or missing daily date values.")
        symbols = data["symbol"].astype("string").str.strip()
        if symbols.isna().any() or symbols.eq("").any():
            raise ValueError("Missing or blank symbol values.")
        closes = pd.to_numeric(data["close"], errors="coerce")
        if closes.isna().any() or (closes <= 0).any():
            raise ValueError("Close prices must be present and greater than zero.")

        normalized.append(pd.DataFrame({
            "date": dates,
            # Keep provider suffixes such as -DELISTED intact; identity mapping
            # is a separate historical research task.
            "ticker": symbols,
            "split_adjusted_close": closes.astype(float),
        }))

    result = pd.concat(normalized, ignore_index=True)
    if result.duplicated(["date", "ticker"]).any():
        raise ValueError("Duplicate date/ticker rows across the supplied daily files.")
    return result.sort_values(["date", "ticker"], kind="stable").reset_index(drop=True)
