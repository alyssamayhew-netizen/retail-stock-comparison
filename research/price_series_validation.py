"""Strict validation helpers for the July 2025 -> July 2026 price pilot.

Yahoo Finance is an unofficial source. This module deliberately refuses to
silently substitute raw Close for dividend-adjusted Adj Close.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date

import pandas as pd


@dataclass(frozen=True)
class PricePoint:
    requested_date: date
    observed_date: date
    close: float
    adjusted_close: float


@dataclass(frozen=True)
class AdjustedReturn:
    ticker: str
    start: PricePoint
    end: PricePoint
    return_fraction: float
    convention: str = "Yahoo Adj Close ratio (split- and dividend-adjusted)"


def normalize_history(history: pd.DataFrame) -> pd.DataFrame:
    """Return clean daily Close/Adj Close series from one yfinance Ticker.history result."""
    if history is None or history.empty:
        raise ValueError("No historical price rows were returned.")
    required = {"Close", "Adj Close"}
    missing = required.difference(history.columns)
    if missing:
        raise ValueError(
            "Missing required price columns: " + ", ".join(sorted(missing))
            + ". Raw Close is not an acceptable substitute for Adj Close."
        )

    frame = history.loc[:, ["Close", "Adj Close"]].copy()
    index = pd.DatetimeIndex(pd.to_datetime(frame.index))
    if index.tz is not None:
        index = index.tz_convert("America/New_York").tz_localize(None)
    frame.index = index.normalize()
    frame = frame.sort_index()
    if frame.index.has_duplicates:
        raise ValueError("Duplicate daily observations found in price history.")

    for column in ("Close", "Adj Close"):
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    frame = frame.dropna(subset=["Close", "Adj Close"])
    if frame.empty or (frame[["Close", "Adj Close"]] <= 0).any().any():
        raise ValueError("Price history contains no usable positive closing prices.")
    return frame


def _point_on_or_after(frame: pd.DataFrame, requested: date) -> PricePoint:
    target = pd.Timestamp(requested)
    eligible = frame.loc[frame.index >= target]
    if eligible.empty:
        raise ValueError(f"No trading session on or after {requested}.")
    observed = eligible.index[0]
    if (observed - target).days > 5:
        raise ValueError(
            f"First available session after {requested} is {observed.date()}, "
            "more than five calendar days later."
        )
    return PricePoint(
        requested_date=requested,
        observed_date=observed.date(),
        close=float(eligible.iloc[0]["Close"]),
        adjusted_close=float(eligible.iloc[0]["Adj Close"]),
    )


def calculate_adjusted_return(
    history: pd.DataFrame,
    ticker: str,
    start_date: date = date(2025, 7, 1),
    end_date: date = date(2026, 7, 1),
) -> AdjustedReturn:
    if end_date <= start_date:
        raise ValueError("End date must be after start date.")
    frame = normalize_history(history)
    start = _point_on_or_after(frame, start_date)
    end = _point_on_or_after(frame, end_date)
    if end.observed_date <= start.observed_date:
        raise ValueError("Selected price observations are not in chronological order.")
    return AdjustedReturn(
        ticker=ticker,
        start=start,
        end=end,
        return_fraction=end.adjusted_close / start.adjusted_close - 1.0,
    )


def download_yahoo_history(ticker: str, start: str = "2025-06-25", end: str = "2026-07-08") -> pd.DataFrame:
    """Download a narrow window with raw and adjusted columns plus corporate actions."""
    import yfinance as yf

    history = yf.Ticker(ticker).history(
        start=start,
        end=end,
        interval="1d",
        auto_adjust=False,
        actions=True,
    )
    return normalize_history(history)
