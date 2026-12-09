import csv
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MultiSnapshotSummaryTests(unittest.TestCase):
    def test_four_periods_and_all_strategies_are_present(self):
        with (ROOT / "MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 16)
        self.assertEqual({row["snapshot_date"] for row in rows}, {
            "2022-07-01", "2023-07-01", "2024-07-01", "2025-07-01"
        })
        self.assertEqual({row["strategy"] for row in rows}, {
            "Risk", "Valuation", "Quality", "Overall"
        })
        for date in {row["snapshot_date"] for row in rows}:
            subset = [row for row in rows if row["snapshot_date"] == date]
            self.assertEqual(len(subset), 4)
            for row in subset:
                calculated = float(row["portfolio_return_pct"]) - float(row["spy_return_pct"])
                self.assertTrue(math.isclose(calculated, float(row["difference_vs_spy_pp"]), abs_tol=1e-8))

    def test_2025_overall_result_matches_existing_pilot(self):
        with (ROOT / "MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        row = next(row for row in rows if row["snapshot_date"] == "2025-07-01" and row["strategy"] == "Overall")
        self.assertEqual(row["selected_tickers"], "COST;TGT;WMT")
        self.assertTrue(math.isclose(float(row["portfolio_return_pct"]), 12.3193333333, abs_tol=1e-8))
        self.assertTrue(math.isclose(float(row["spy_return_pct"]), 22.0794, abs_tol=1e-8))

    def test_report_discloses_cross_snapshot_limitations(self):
        report = (ROOT / "MULTI_SNAPSHOT_STRATEGY_COMPARISON.md").read_text(encoding="utf-8")
        self.assertIn("survivorship/current-universe bias", report)
        self.assertIn("Finance and operating lease liabilities are excluded from the debt measure", report)
        self.assertIn("not evidence that the factors predict future returns", report)


if __name__ == "__main__":
    unittest.main()
