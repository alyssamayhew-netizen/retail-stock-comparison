"""Fetch the July 2022–July 2023 six-stock universe/SPY adjusted-price endpoints from Yahoo Finance.

This uses the free, unofficial yfinance interface. Yahoo may revise historical data. This script records the retrieval date and exact requested trading sessions.
The downloaded Adj Close series is used for total-return comparisons; no separate
dividend cash flow is added, avoiding double counting.
"""
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DAILY_OUTPUT = ROOT / "PILOT_2022_DAILY_ADJUSTED_PRICES_SIX_STOCKS_SPY.csv"
ENDPOINT_OUTPUT = ROOT / "PILOT_2022_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv"
TICKERS = ("WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY")
START_DATE = "2022-07-01"
END_DATE = "2023-07-03"
DOWNLOAD_START = "2022-07-01"
DOWNLOAD_END_EXCLUSIVE = "2023-07-04"


def endpoint_return(start_adj_close, end_adj_close):
    start = float(start_adj_close)
    end = float(end_adj_close)
    if start <= 0 or end <= 0:
        raise ValueError("Adjusted closes must be positive.")
    return end / start - 1.0


def fetch_prices():
    import yfinance as yf

    frame = yf.download(
        tickers=list(TICKERS),
        start=DOWNLOAD_START,
        end=DOWNLOAD_END_EXCLUSIVE,
        interval="1d",
        auto_adjust=False,
        actions=True,
        group_by="ticker",
        progress=False,
        threads=False,
    )
    if frame is None or frame.empty:
        raise RuntimeError("Yahoo Finance returned no daily price observations.")

    daily_rows = []
    endpoint_rows = []
    for ticker in TICKERS:
        if ticker not in frame.columns.get_level_values(0):
            raise RuntimeError(f"Yahoo Finance response is missing {ticker}.")
        data = frame[ticker].copy()
        data.index = data.index.strftime("%Y-%m-%d")
        data = data.dropna(subset=["Close", "Adj Close"])
        if START_DATE not in data.index or END_DATE not in data.index:
            raise RuntimeError(
                f"{ticker}: expected exact trading dates {START_DATE} and {END_DATE}; "
                f"received {data.index.min()} through {data.index.max()}."
            )

        for date, row in data.iterrows():
            daily_rows.append({
                "date": date,
                "ticker": ticker,
                "open": row.get("Open"),
                "high": row.get("High"),
                "low": row.get("Low"),
                "close": row.get("Close"),
                "adj_close": row.get("Adj Close"),
                "volume": row.get("Volume"),
                "dividends": row.get("Dividends", 0.0),
                "stock_splits": row.get("Stock Splits", 0.0),
                "source": "Yahoo Finance via yfinance; unofficial",
            })

        start = data.loc[START_DATE]
        end = data.loc[END_DATE]
        total_return = endpoint_return(start["Adj Close"], end["Adj Close"])
        price_return = endpoint_return(start["Close"], end["Close"])
        endpoint_rows.append({
            "ticker": ticker,
            "start_date": START_DATE,
            "end_date": END_DATE,
            "start_close": float(start["Close"]),
            "end_close": float(end["Close"]),
            "start_adj_close": float(start["Adj Close"]),
            "end_adj_close": float(end["Adj Close"]),
            "price_return_pct": price_return * 100,
            "total_return_pct": total_return * 100,
            "dividend_and_split_adjustment_included": True,
            "separate_dividends_added": False,
            "source": "Yahoo Finance via yfinance; unofficial and subject to revision",
            "status": "retrieved_exact_daily_endpoints",
        })

    with DAILY_OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(daily_rows[0]))
        writer.writeheader()
        writer.writerows(daily_rows)
    with ENDPOINT_OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(endpoint_rows[0]))
        writer.writeheader()
        writer.writerows(endpoint_rows)

    return endpoint_rows


if __name__ == "__main__":
    for result in fetch_prices():
        print(
            f'{result["ticker"]}: {result["total_return_pct"]:.4f}% total return '
            f'({result["start_date"]} to {result["end_date"]})'
        )
