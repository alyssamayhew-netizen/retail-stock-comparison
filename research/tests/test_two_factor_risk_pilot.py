import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import two_factor_risk_pilot as pilot


class TwoFactorRiskPilotTests(unittest.TestCase):
    def test_percentile_directions_and_ties(self):
        values = {"A": 1.0, "B": 2.0, "C": 2.0, "D": 4.0}
        higher = pilot.percentile_ranks(values, higher_is_better=True)
        lower = pilot.percentile_ranks(values, higher_is_better=False)
        self.assertEqual(higher["D"], 100.0)
        self.assertEqual(higher["B"], 62.5)
        self.assertEqual(higher["C"], 62.5)
        self.assertEqual(lower["A"], 100.0)
        self.assertEqual(lower["D"], 25.0)

    def test_real_pilot_ranking_and_returns(self):
        financials, prices = pilot.load_inputs()
        ranked, portfolio, benchmark = pilot.build_results(financials, prices)
        self.assertEqual([r["ticker"] for r in ranked], ["LOW", "COST", "WMT", "HD", "TGT", "AZO"])
        self.assertEqual([r["ticker"] for r in ranked[:3]], ["LOW", "COST", "WMT"])
        self.assertAlmostEqual(portfolio, 1.6591, places=4)
        self.assertAlmostEqual(benchmark, 22.0794, places=4)

    def test_generated_artifact_has_six_unique_rows(self):
        financials, prices = pilot.load_inputs()
        ranked, portfolio, benchmark = pilot.build_results(financials, prices)
        pilot.write_outputs(ranked, portfolio, benchmark)
        import csv
        with pilot.OUTPUT.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 6)
        self.assertEqual(len({r["ticker"] for r in rows}), 6)
        self.assertEqual(sum(r["selected_top_three"] == "True" for r in rows), 3)


if __name__ == "__main__":
    unittest.main()
