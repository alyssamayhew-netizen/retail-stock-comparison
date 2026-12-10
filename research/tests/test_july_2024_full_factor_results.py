import csv
import unittest
from pathlib import Path

from research.full_factor_pilot_2024 import calculate, write_artifacts

ROOT = Path(__file__).resolve().parents[1]
TICKERS = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}


class July2024FullFactorTests(unittest.TestCase):
    def test_all_six_companies_have_point_in_time_inputs_and_returns(self):
        rows, prices = calculate()
        self.assertEqual({r["ticker"] for r in rows}, TICKERS)
        self.assertEqual(set(prices), TICKERS | {"SPY"})
        for row in rows:
            self.assertGreaterEqual(row["overall_score"], 0)
            self.assertLessEqual(row["overall_score"], 100)
            self.assertTrue(-100 < row["forward_return_pct"] < 200)

    def test_returns_use_adjusted_close_endpoint_file(self):
        with (ROOT / "PILOT_2024_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv").open(newline="", encoding="utf-8") as f:
            prices = {r["ticker"]: r for r in csv.DictReader(f)}
        # Yahoo occasionally revises adjusted-close history by tiny amounts.
        self.assertAlmostEqual(float(prices["SPY"]["total_return_pct"]), 14.6703042128, places=3)
        self.assertAlmostEqual(float(prices["WMT"]["total_return_pct"]), 47.0789035812, places=3)
        self.assertAlmostEqual(float(prices["TGT"]["total_return_pct"]), -26.2155314969, places=3)

    def test_strategy_artifacts_reconcile_to_selected_holdings(self):
        rows, strategies = write_artifacts()
        self.assertEqual(len(rows), 6)
        self.assertEqual(len(strategies), 4)
        by_name = {r["strategy"]: r for r in strategies}
        for name, result in by_name.items():
            selected = result["selected_tickers"].split(";")
            self.assertEqual(len(selected), 3, name)
            self.assertEqual(len(set(selected)), 3, name)
            expected = sum(next(r["forward_return_pct"] for r in rows if r["ticker"] == t) for t in selected) / 3
            self.assertAlmostEqual(result["portfolio_return_pct"], expected, places=10)
        self.assertEqual(by_name["Overall"]["selected_tickers"], "COST;TGT;WMT")
        self.assertAlmostEqual(by_name["Overall"]["portfolio_return_pct"], 12.6851291204, places=3)
        self.assertAlmostEqual(by_name["Overall"]["difference_vs_spy_pp"], -1.9851750924, places=3)


if __name__ == "__main__":
    unittest.main()
