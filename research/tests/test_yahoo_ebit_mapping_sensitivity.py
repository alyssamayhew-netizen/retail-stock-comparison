import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from yahoo_ebit_mapping_sensitivity import calculate, write_artifacts


class YahooEbitMappingSensitivityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.summary = calculate(ROOT)

    def test_six_unique_companies(self):
        self.assertEqual({r["ticker"] for r in self.rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})

    def test_operating_income_candidate_matches_source_audit(self):
        expected = {"WMT": 29348, "TGT": 5566, "HD": 21526, "LOW": 10466, "COST": 9285, "AZO": 3788.708}
        for row in self.rows:
            self.assertTrue(math.isclose(row["operating_income_ebit_usd_millions"], expected[row["ticker"]], abs_tol=1e-9))

    def test_factor_sensitivity_examples(self):
        by_ticker = {r["ticker"]: r for r in self.rows}
        self.assertTrue(math.isclose(by_ticker["TGT"]["operating_income_ey"], 5566 / 59708.897910, rel_tol=1e-10))
        self.assertTrue(math.isclose(by_ticker["COST"]["operating_income_roc"], 9285 / 27814, rel_tol=1e-10))
        self.assertTrue(by_ticker["HD"]["operating_income_altman_z"] < by_ticker["HD"]["current_pilot_altman_z"])

    def test_strategy_summaries_include_all_four_categories(self):
        self.assertEqual(set(self.summary["base_strategies"]), {"Risk", "Valuation", "Quality", "Overall"})
        self.assertEqual(set(self.summary["operating_income_strategies"]), {"Risk", "Valuation", "Quality", "Overall"})
        for result in self.summary["operating_income_strategies"].values():
            self.assertEqual(len(result["tickers"]), 3)

    def test_artifacts_are_written(self):
        write_artifacts(ROOT)
        self.assertTrue((ROOT / "PILOT_2025_EBIT_MAPPING_SENSITIVITY_RESULTS.csv").exists())
        report = (ROOT / "PILOT_2025_EBIT_MAPPING_SENSITIVITY.md").read_text(encoding="utf-8")
        self.assertIn("not an authenticated 2025 Yahoo data snapshot", report)


if __name__ == "__main__":
    unittest.main()
