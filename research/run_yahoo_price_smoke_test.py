"""One-off live Yahoo Finance price smoke test for the six-stock pilot + SPY.

This prints only validation summaries and adjusted returns; it does not save or
commit raw daily price history.
"""
from __future__ import annotations

import json
from datetime import date

import yfinance as yf

from price_series_validation import calculate_adjusted_return

TICKERS = ("WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY")
START = date(2025, 7, 1)
END = date(2026, 7, 1)


def main() -> int:
    results = []
    failures = []
    for ticker in TICKERS:
        try:
            history = yf.Ticker(ticker).history(
                start="2025-06-25",
                end="2026-07-08",
                interval="1d",
                auto_adjust=False,
                actions=True,
            )
            result = calculate_adjusted_return(history, ticker, START, END)
            dividends = history["Dividends"] if "Dividends" in history else []
            splits = history["Stock Splits"] if "Stock Splits" in history else []
            results.append({
                "ticker": ticker,
                "rows": int(len(history)),
                "start_date": result.start.observed_date.isoformat(),
                "start_close": round(result.start.close, 6),
                "start_adj_close": round(result.start.adjusted_close, 6),
                "end_date": result.end.observed_date.isoformat(),
                "end_close": round(result.end.close, 6),
                "end_adj_close": round(result.end.adjusted_close, 6),
                "adjusted_return_pct": round(result.return_fraction * 100, 4),
                "dividend_events": int((dividends != 0).sum()) if hasattr(dividends, "sum") else 0,
                "dividend_amount_sum": round(float(dividends.sum()), 6) if hasattr(dividends, "sum") else 0.0,
                "split_events": int((splits != 0).sum()) if hasattr(splits, "sum") else 0,
                "convention": result.convention,
            })
        except Exception as exc:
            failures.append({"ticker": ticker, "error": f"{type(exc).__name__}: {exc}"})

    print("YAHOO_PRICE_PILOT_RESULT=" + json.dumps({
        "start_requested": START.isoformat(),
        "end_requested": END.isoformat(),
        "results": results,
        "failures": failures,
    }, sort_keys=True))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
