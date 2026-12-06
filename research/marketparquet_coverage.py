"""Coverage diagnostics for normalized daily price panels.

This module compares observed ticker/date rows with an independently supplied
market-session calendar and dated listing windows. It does not infer listing
dates from the price file: doing so would hide missing history.
"""
from __future__ import annotations

import pandas as pd


REQUIRED_COLUMNS = {"date", "ticker", "split_adjusted_close"}


def audit_price_coverage(
    prices: pd.DataFrame,
    expected_sessions: list | pd.DatetimeIndex,
    ticker_windows: dict[str, tuple],
) -> dict:
    """Measure daily coverage within externally supplied ticker listing windows.

    ticker_windows maps each ticker to (first_expected_session, last_expected_session).
    Boundaries are inclusive and snapped to the supplied session calendar.
    """
    missing_columns = REQUIRED_COLUMNS.difference(prices.columns)
    if missing_columns:
        raise ValueError(f"Missing normalized price columns: {sorted(missing_columns)}")

    data = prices.loc[:, sorted(REQUIRED_COLUMNS)].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce").dt.normalize()
    data["ticker"] = data["ticker"].astype("string").str.strip()
    data["split_adjusted_close"] = pd.to_numeric(
        data["split_adjusted_close"], errors="coerce"
    )
    if data["date"].isna().any():
        raise ValueError("Price panel contains missing or invalid dates.")
    if data["ticker"].isna().any() or data["ticker"].eq("").any():
        raise ValueError("Price panel contains missing or blank tickers.")
    if data["split_adjusted_close"].isna().any() or (
        data["split_adjusted_close"] <= 0
    ).any():
        raise ValueError("Price panel contains missing or nonpositive closes.")
    if data.duplicated(["date", "ticker"]).any():
        raise ValueError("Price panel contains duplicate date/ticker rows.")

    sessions = pd.DatetimeIndex(
        pd.to_datetime(expected_sessions, errors="coerce")
    ).normalize().dropna().unique().sort_values()
    if len(sessions) == 0:
        raise ValueError("At least one valid expected market session is required.")
    if not ticker_windows:
        raise ValueError("At least one dated ticker listing window is required.")

    observed_tickers = set(data["ticker"].astype(str))
    window_tickers = set(ticker_windows)
    unexpected_tickers = sorted(observed_tickers - window_tickers)

    per_ticker = []
    for ticker, (start, end) in sorted(ticker_windows.items()):
        start = pd.Timestamp(start).normalize()
        end = pd.Timestamp(end).normalize()
        if pd.isna(start) or pd.isna(end) or start > end:
            raise ValueError(f"Invalid listing window for {ticker}.")
        expected = sessions[(sessions >= start) & (sessions <= end)]
        actual = pd.DatetimeIndex(
            data.loc[data["ticker"].astype(str) == str(ticker), "date"].unique()
        ).sort_values()
        missing = expected.difference(actual)
        extra = actual.difference(expected)
        count = len(expected)
        per_ticker.append({
            "ticker": str(ticker),
            "expected_sessions": int(count),
            "observed_sessions": int(len(expected.intersection(actual))),
            "missing_sessions": int(len(missing)),
            "coverage_pct": round(100 * len(expected.intersection(actual)) / count, 2)
                if count else None,
            "first_observed": str(actual.min().date()) if len(actual) else None,
            "last_observed": str(actual.max().date()) if len(actual) else None,
            "out_of_window_rows": int(len(extra)),
            "missing_session_dates": [str(d.date()) for d in missing],
        })

    expected_total = sum(x["expected_sessions"] for x in per_ticker)
    observed_total = sum(x["observed_sessions"] for x in per_ticker)
    return {
        "rows": int(len(data)),
        "expected_tickers": len(ticker_windows),
        "observed_tickers": len(observed_tickers),
        "unexpected_tickers": unexpected_tickers,
        "expected_ticker_sessions": int(expected_total),
        "observed_ticker_sessions": int(observed_total),
        "missing_ticker_sessions": int(expected_total - observed_total),
        "coverage_pct": round(100 * observed_total / expected_total, 2)
            if expected_total else None,
        "per_ticker": per_ticker,
        "interpretation": (
            "Coverage is measured only against externally supplied listing windows "
            "and market sessions; verify both independently before treating gaps "
            "as missing data."
        ),
    }
