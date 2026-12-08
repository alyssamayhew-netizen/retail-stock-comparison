import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from full_factor_pilot import calculate_from_sources, percentile_ranks


class FullFactorPilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ranked, cls.summary = calculate_from_sources(ROOT)

    def test_percentile_directions_and_ties(self):
        self.assertEqual(percentile_ranks([10, 20, 30]), [100 / 3, 200 / 3, 100])
        self.assertEqual(percentile_ranks([10, 20, 30], lower_is_better=True), [100, 200 / 3, 100 / 3])
        self.assertEqual(percentile_ranks([1, 2, 2, 4]), [25.0, 62.5, 62.5, 100.0])

    def test_six_unique_pilot_companies(self):
        self.assertEqual(len(self.ranked), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.ranked), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])

    def test_expected_overall_ranking_and_scores(self):
        self.assertEqual([row["ticker"] for row in self.ranked], ["COST", "TGT", "WMT", "AZO", "HD", "LOW"])
        expected = {"COST": 63.8888888889, "TGT": 63.0555555556, "WMT": 62.5, "AZO": 57.7777777778, "HD": 56.1111111111, "LOW": 46.6666666667}
        for row in self.ranked:
            self.assertTrue(math.isclose(row["overall_score"], expected[row["ticker"]], abs_tol=1e-8))

    def test_category_weights_and_overall_average(self):
        for row in self.ranked:
            self.assertTrue(math.isclose(row["overall_score"], (row["risk_score"] + row["valuation_score"] + row["quality_score"]) / 3, abs_tol=1e-12))
        costco = next(row for row in self.ranked if row["ticker"] == "COST")
        self.assertTrue(math.isclose(costco["risk_score"], 40.0, abs_tol=1e-12))
        self.assertTrue(math.isclose(costco["valuation_score"], 75.0, abs_tol=1e-12))
        self.assertTrue(math.isclose(costco["quality_score"], 76.6666666667, abs_tol=1e-8))

    def test_top_three_portfolio_and_spy_comparison(self):
        self.assertEqual(self.summary["selected_tickers"], ["COST", "TGT", "WMT"])
        self.assertTrue(math.isclose(self.summary["portfolio_return_pct"], 12.3193333333, abs_tol=1e-8))
        self.assertTrue(math.isclose(self.summary["benchmark_return_pct"], 22.0794, abs_tol=1e-8))
        self.assertTrue(math.isclose(self.summary["difference_percentage_points"], -9.7600666667, abs_tol=1e-8))

    def test_all_source_prices_use_exact_pilot_dates(self):
        for row in self.ranked:
            self.assertEqual(row["snapshot_date"], "2025-07-01")
            self.assertEqual(row["return_end_date"], "2026-07-01")


if __name__ == "__main__":
    unittest.main()
