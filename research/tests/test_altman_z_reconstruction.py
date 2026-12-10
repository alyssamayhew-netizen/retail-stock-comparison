import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from altman_z_reconstruction import calculate


class AltmanZReconstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "PILOT_2025_ALTMAN_Z_INPUTS.csv").open(newline="", encoding="utf-8") as handle:
            cls.inputs = list(csv.DictReader(handle))
        cls.results = calculate(cls.inputs)

    def test_six_snapshot_companies(self):
        self.assertEqual(len(self.results), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.results), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])

    def test_expected_altman_z_values(self):
        expected = {
            "WMT": 2.6453355433,
            "TGT": 1.8543366986,
            "HD": 1.7036601670,
            "LOW": 1.9564225387,
            "COST": 3.7049767442,
            "AZO": 1.0951192512,
        }
        for row in self.results:
            self.assertTrue(math.isclose(row["altman_z"], expected[row["ticker"]], abs_tol=1e-9))

    def test_ratio_fields_are_unweighted_inputs(self):
        by_ticker = {row["ticker"]: row for row in self.results}
        self.assertTrue(math.isclose(by_ticker["WMT"]["working_capital_to_assets"], -0.0656613872242862, abs_tol=1e-12))
        self.assertTrue(math.isclose(by_ticker["WMT"]["sales_to_assets"], 2.610908547176, abs_tol=1e-12))

    def test_negative_retained_earnings_are_preserved(self):
        by_ticker = {row["ticker"]: row for row in self.inputs}
        self.assertEqual(float(by_ticker["LOW"]["retained_earnings_usd_millions"]), -14799.0)
        self.assertEqual(float(by_ticker["AZO"]["retained_earnings_usd_millions"]), -4424.982)

    def test_duplicate_ticker_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(self.inputs + [self.inputs[0]])

    def test_nonpositive_total_liabilities_are_rejected(self):
        rows = [dict(row) for row in self.inputs]
        rows[0]["total_liabilities_usd_millions"] = "0"
        with self.assertRaises(ValueError):
            calculate(rows)


if __name__ == "__main__":
    unittest.main()
