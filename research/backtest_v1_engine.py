"""Small, transparent annual-rebalance backtest engine for validated input data.

Input score rows must represent point-in-time scores, with an available_date
that is no later than the rebalance date. Price data must use one consistent
adjusted/total-return convention for stocks and benchmark.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable

import pandas as pd

STRATEGIES = {
    "Overall": "overall_score",
    "Risk": "risk_score",
    "Valuation": "valuation_score",
    "Quality": "quality_score",
}


@dataclass(frozen=True)
class BacktestConfig:
    top_n: int = 20
    first_rebalance: str = "2010-07-01"
    last_rebalance: str = "2017-07-01"


def _validate_inputs(scores: pd.DataFrame, prices: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    required_scores = {"ticker", "available_date", *STRATEGIES.values()}
    required_prices = {"date", "ticker", "adjusted_close"}
    missing_scores = required_scores - set(scores.columns)
    missing_prices = required_prices - set(prices.columns)
    if missing_scores:
        raise ValueError(f"Scores missing columns: {sorted(missing_scores)}")
    if missing_prices:
        raise ValueError(f"Prices missing columns: {sorted(missing_prices)}")

    s = scores.copy()
    p = prices.copy()
    s["ticker"] = s["ticker"].astype(str).str.upper().str.strip()
    p["ticker"] = p["ticker"].astype(str).str.upper().str.strip()
    s["available_date"] = pd.to_datetime(s["available_date"], errors="coerce")
    p["date"] = pd.to_datetime(p["date"], errors="coerce")
    p["adjusted_close"] = pd.to_numeric(p["adjusted_close"], errors="coerce")
    for col in STRATEGIES.values():
        s[col] = pd.to_numeric(s[col], errors="coerce")

    s = s.dropna(subset=["ticker", "available_date"])
    p = p.dropna(subset=["date", "ticker", "adjusted_close"])
    p = p[p["adjusted_close"] > 0]
    if p.duplicated(["date", "ticker"]).any():
        raise ValueError("Prices contain duplicate date/ticker rows.")
    return s, p.sort_values(["ticker", "date"])


def _period_return(price_lookup: pd.DataFrame, ticker: str, start: pd.Timestamp,
                   end: pd.Timestamp) -> float | None:
    rows = price_lookup.get(ticker)
    if rows is None or rows.empty:
        return None
    # Buy at the first available close strictly after rebalance date;
    # value at the last available close on or before the next rebalance date.
    window = rows[(rows["date"] > start) & (rows["date"] <= end)]
    if len(window) < 2:
        return None
    first = float(window.iloc[0]["adjusted_close"])
    last = float(window.iloc[-1]["adjusted_close"])
    return last / first - 1.0


def _metrics(annual_returns: Iterable[float | None]) -> dict:
    raw = pd.Series(list(annual_returns), dtype="float64")
    valid = raw.dropna()
    period_count = len(raw)
    missing_count = period_count - len(valid)
    if period_count == 0:
        return {
            "periods": 0, "valid_periods": 0, "missing_periods": 0,
            "cumulative_return": None, "cagr": None,
            "annualized_volatility": None, "max_drawdown_annual_checkpoints": None,
        }
    # Never compress missing calendar years into adjacent annual returns.
    # If any period is unavailable, summary performance metrics are withheld.
    if missing_count:
        return {
            "periods": period_count, "valid_periods": len(valid),
            "missing_periods": missing_count, "cumulative_return": None,
            "cagr": None, "annualized_volatility": None,
            "max_drawdown_annual_checkpoints": None,
        }

    wealth = (1.0 + raw).cumprod()
    cagr = float(wealth.iloc[-1] ** (1.0 / period_count) - 1.0)
    volatility = float(raw.std(ddof=1)) if period_count > 1 else None
    # Include initial capital (1.0), so a loss in the first year is counted.
    wealth_with_initial = pd.concat([pd.Series([1.0]), wealth], ignore_index=True)
    drawdown = wealth_with_initial / wealth_with_initial.cummax() - 1.0
    return {
        "periods": period_count,
        "valid_periods": period_count,
        "missing_periods": 0,
        "cumulative_return": float(wealth.iloc[-1] - 1.0),
        "cagr": cagr,
        "annualized_volatility": volatility,
        # Annual observations cannot capture intra-year drawdowns.
        "max_drawdown_annual_checkpoints": float(drawdown.min()),
    }


def run_annual_backtest(
    scores: pd.DataFrame,
    prices: pd.DataFrame,
    benchmark_prices: pd.DataFrame,
    config: BacktestConfig = BacktestConfig(),
) -> dict:
    """Run equal-weight top-N strategies and a benchmark over annual periods.

    scores: ticker, available_date, overall_score, risk_score,
            valuation_score, quality_score. Each row is a dated score snapshot.
    prices: date, ticker, adjusted_close.
    benchmark_prices: date, adjusted_close for one broad-market benchmark.

    Rebalance dates repeat annually using the month/day in first_rebalance
    (July 1 by default). Only score snapshots available by that date are eligible. The
    engine does not create historical scores or fix survivorship bias; those
    properties must be established by the upstream data.
    """
    if config.top_n < 1:
        raise ValueError("top_n must be at least 1.")
    s, p = _validate_inputs(scores, prices)
    b_required = {"date", "adjusted_close"}
    if not b_required.issubset(benchmark_prices.columns):
        raise ValueError(f"Benchmark missing columns: {sorted(b_required - set(benchmark_prices.columns))}")
    b = benchmark_prices.copy()
    b["date"] = pd.to_datetime(b["date"], errors="coerce")
    b["adjusted_close"] = pd.to_numeric(b["adjusted_close"], errors="coerce")
    b = b.dropna(subset=["date", "adjusted_close"]).sort_values("date")
    b = b[b["adjusted_close"] > 0]
    if b["date"].duplicated().any():
        raise ValueError("Benchmark contains duplicate dates.")

    price_lookup = {ticker: frame.reset_index(drop=True)
                    for ticker, frame in p.groupby("ticker")}
    results: Dict[str, list] = {name: [] for name in STRATEGIES}
    benchmark_returns = []
    annual_rows = []

    first = pd.Timestamp(config.first_rebalance)
    last = pd.Timestamp(config.last_rebalance)
    dates = pd.date_range(first, last, freq=pd.DateOffset(years=1))
    if len(dates) < 2:
        raise ValueError("Choose at least two annual rebalance dates.")

    for start, end in zip(dates[:-1], dates[1:]):
        eligible = s[s["available_date"] <= start].copy()
        # Keep the most recently available score snapshot per ticker.
        eligible = (eligible.sort_values("available_date")
                    .drop_duplicates("ticker", keep="last"))
        benchmark_window = b[(b["date"] > start) & (b["date"] <= end)]
        benchmark_return = None
        if len(benchmark_window) >= 2:
            benchmark_return = (
                float(benchmark_window.iloc[-1]["adjusted_close"]) /
                float(benchmark_window.iloc[0]["adjusted_close"]) - 1.0
            )
        benchmark_returns.append(benchmark_return)

        period_result = {
            "period_start": start.date().isoformat(),
            "period_end": end.date().isoformat(),
            "benchmark_return": benchmark_return,
        }
        for strategy, column in STRATEGIES.items():
            ranked = eligible.dropna(subset=[column]).sort_values(
                [column, "ticker"], ascending=[False, True]
            ).head(config.top_n)
            constituent_returns = []
            for ticker in ranked["ticker"]:
                value = _period_return(price_lookup, ticker, start, end)
                if value is not None:
                    constituent_returns.append(value)
            # Do not disguise a partially observed portfolio as a fully
            # invested top-N portfolio. Missing constituents make the period
            # unavailable; holdings_used remains visible for diagnosis.
            portfolio_return = None
            if len(constituent_returns) == len(ranked) and len(ranked) > 0:
                portfolio_return = sum(constituent_returns) / len(constituent_returns)
            results[strategy].append(portfolio_return)
            period_result[strategy] = portfolio_return
            period_result[f"{strategy.lower()}_holdings_selected"] = len(ranked)
            period_result[f"{strategy.lower()}_holdings_used"] = len(constituent_returns)
        annual_rows.append(period_result)

    summary = {name: _metrics(values) for name, values in results.items()}
    summary["Benchmark"] = _metrics(benchmark_returns)
    return {
        "annual_results": pd.DataFrame(annual_rows),
        "summary": summary,
        "notes": [
            "Equal-weight top-N portfolios; a period is unavailable if any selected holding lacks a complete return observation.",
            "Score snapshots must be historically point-in-time; this engine only enforces available_date <= rebalance date.",
            "Adjusted-price definitions must consistently account for splits and dividends for stocks and benchmark.",
            "Summary metrics are withheld when any annual period is missing; missing years are never silently compressed.",
            "Maximum drawdown uses annual checkpoints, includes initial capital, and understates intra-year drawdowns.",
            "No transaction costs, taxes, slippage, or delisting proceeds are added by this engine.",
            "Historical universe completeness and survivorship bias must be assessed upstream.",
        ],
    }
