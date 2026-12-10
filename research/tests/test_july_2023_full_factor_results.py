import csv
from pathlib import Path

from research.full_factor_pilot_2023 import calculate, write_artifacts

ROOT = Path(__file__).resolve().parents[1]

def test_july_2023_full_factor_results_are_reproducible():
    rows, prices = calculate()
    assert {r["ticker"] for r in rows} == {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}
    by_ticker = {r["ticker"]: r for r in rows}
    assert abs(by_ticker["TGT"]["overall_score"] - 72.2222222222) < 1e-8
    assert abs(by_ticker["COST"]["overall_score"] - 66.9444444444) < 1e-8
    assert abs(by_ticker["WMT"]["snoa"] - 0.4701579378) < 1e-8
    assert abs(by_ticker["WMT"]["ey"] - 0.0425408281) < 1e-8
    assert abs(prices["SPY"]["total_return_pct"] - 24.6012510638) < 1e-8

def test_july_2023_strategy_artifacts():
    rows, strategies = write_artifacts()
    by_name = {r["strategy"]: r for r in strategies}
    assert by_name["Overall"]["selected_tickers"] == "TGT;COST;WMT"
    assert abs(by_name["Overall"]["portfolio_return_pct"] - 34.1447173697) < 1e-8
    assert abs(by_name["Overall"]["difference_vs_spy_pp"] - 9.5434663059) < 1e-8
    with (ROOT / "PILOT_2023_FULL_FACTOR_RESULTS.csv").open(newline="", encoding="utf-8") as f:
        assert len(list(csv.DictReader(f))) == 6
    with (ROOT / "PILOT_2023_STRATEGY_COMPARISON.csv").open(newline="", encoding="utf-8") as f:
        assert len(list(csv.DictReader(f))) == 4
