import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from full_factor_pilot import calculate_from_sources, percentile_ranks, write_artifacts


class FullFactorPilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ranked, cls.summary = calculate_from_sources(ROOT)

    def test_percentile_directions_and_ties(self):
        for actual, expected in zip(percentile_ranks([10, 20, 30]), [100 / 3, 200 / 3, 100]):
            self.assertTrue(math.isclose(actual, expected, abs_tol=1e-12))
        for actual, expected in zip(percentile_ranks([10, 20, 30], lower_is_better=True), [100, 200 / 3, 100 / 3]):
            self.assertTrue(math.isclose(actual, expected, abs_tol=1e-12))
        self.assertEqual(percentile_ranks([1, 2, 2, 4]), [25.0, 62.5, 62.5, 100.0])

    def test_six_unique_pilot_companies(self):
        self.assertEqual(len(self.ranked), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.ranked), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])

    def test_expected_overall_ranking_and_scores(self):
        self.assertEqual([row["ticker"] for row in self.ranked], ["LOW", "HD", "AZO", "WMT", "TGT", "COST"])
        expected = {"LOW": 70.0, "HD": 60.5555555556, "AZO": 58.8888888889, "WMT": 54.1666666667, "TGT": 53.6111111111, "COST": 52.7777777778}
        for row in self.ranked:
            self.assertTrue(math.isclose(row["overall_score"], expected[row["ticker"]], abs_tol=1e-8))

    def test_category_weights_and_overall_average(self):
        for row in self.ranked:
            self.assertTrue(math.isclose(row["overall_score"], (row["risk_score"] + row["valuation_score"] + row["quality_score"]) / 3, abs_tol=1e-12))
        lowes = next(row for row in self.ranked if row["ticker"] == "LOW")
        self.assertTrue(math.isclose(lowes["risk_score"], 78.3333333333, abs_tol=1e-8))
        self.assertTrue(math.isclose(lowes["valuation_score"], 50.0, abs_tol=1e-12))
        self.assertTrue(math.isclose(lowes["quality_score"], 81.6666666667, abs_tol=1e-8))

    def test_top_three_portfolio_and_spy_comparison(self):
        self.assertEqual(self.summary["selected_tickers"], ["LOW", "HD", "AZO"])
        self.assertTrue(math.isclose(self.summary["portfolio_return_pct"], -5.9898, abs_tol=1e-8))
        self.assertTrue(math.isclose(self.summary["benchmark_return_pct"], 22.0794, abs_tol=1e-8))
        self.assertTrue(math.isclose(self.summary["difference_percentage_points"], -28.0692, abs_tol=1e-8))

    def test_category_strategy_portfolios(self):
        expected = {
            "Risk": (["LOW", "COST", "WMT"], 1.6591),
            "Valuation": (["TGT", "WMT", "HD"], 13.0549333333),
            "Quality": (["AZO", "HD", "LOW"], -5.9898),
            "Overall": (["LOW", "HD", "AZO"], -5.9898),
        }
        for strategy, (tickers, result) in expected.items():
            details = self.summary["category_strategies"][strategy]
            self.assertEqual(details["selected_tickers"], tickers)
            self.assertTrue(math.isclose(details["portfolio_return_pct"], result, abs_tol=1e-8))

    def test_writer_recreates_full_factor_and_category_artifacts(self):
        ranked, summary = write_artifacts(ROOT)
        with (ROOT / "PILOT_2025_FULL_FACTOR_RESULTS.csv").open(newline="", encoding="utf-8") as handle:
            full_rows = list(csv.DictReader(handle))
        with (ROOT / "PILOT_2025_CATEGORY_STRATEGY_COMPARISON.csv").open(newline="", encoding="utf-8") as handle:
            category_rows = list(csv.DictReader(handle))
        report = (ROOT / "PILOT_2025_FULL_FACTOR_COMPARISON.md").read_text(encoding="utf-8")
        self.assertEqual(len(full_rows), 6)
        self.assertEqual(len(category_rows), 12)
        self.assertIn("Category-only comparison", report)
        self.assertEqual(summary["selected_tickers"], ["LOW", "HD", "AZO"])

    def test_all_source_prices_use_exact_pilot_dates(self):
        for row in self.ranked:
            self.assertEqual(row["snapshot_date"], "2025-07-01")
            self.assertEqual(row["return_end_date"], "2026-07-01")


if __name__ == "__main__":
    unittest.main()
