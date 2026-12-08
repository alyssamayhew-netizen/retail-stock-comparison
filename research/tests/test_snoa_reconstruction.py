import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from snoa_reconstruction import calculate


class SNOAReconstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "PILOT_2025_SNOA_INPUTS.csv").open(newline="", encoding="utf-8") as handle:
            cls.inputs = list(csv.DictReader(handle))
        cls.results = calculate(cls.inputs)

    def test_six_point_in_time_company_inputs(self):
        self.assertEqual(len(self.inputs), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.inputs), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])
        for row in self.inputs:
            self.assertLessEqual(row["annual_filing_date"], row["snapshot_date"])
            self.assertEqual(row["snapshot_date"], "2025-07-01")

    def test_expected_snoa_values(self):
        expected = {
            "AZO": (9024.381, -4749.614, 0.2315131838557922),
            "COST": (5897.0, 23622.0, 0.2808637997450989),
            "HD": (53383.0, 6640.0, 0.6072056513280413),
            "LOW": (35487.0, -14231.0, 0.4522991972530277),
            "TGT": (15940.0, 14666.0, 0.4473679655178383),
            "WMT": (39067.0, 91013.0, 0.4886493905828857),
        }
        self.assertEqual(len(self.results), 6)
        for row in self.results:
            debt, equity, ratio = expected[row["ticker"]]
            self.assertTrue(math.isclose(row["total_debt_usd_millions"], debt, abs_tol=1e-6))
            self.assertTrue(math.isclose(row["common_stock_equity_usd_millions"], equity, abs_tol=1e-6))
            self.assertTrue(math.isclose(row["snoa"], ratio, abs_tol=1e-12))

    def test_negative_equity_is_not_silently_zeroed(self):
        by_ticker = {row["ticker"]: row for row in self.results}
        self.assertEqual(by_ticker["LOW"]["common_stock_equity_usd_millions"], -14231.0)
        self.assertEqual(by_ticker["AZO"]["common_stock_equity_usd_millions"], -4749.614)

    def test_duplicate_ticker_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(self.inputs + [self.inputs[0]])

    def test_post_snapshot_filing_is_rejected(self):
        rows = [dict(row) for row in self.inputs]
        rows[0]["annual_filing_date"] = "2025-07-02"
        with self.assertRaises(ValueError):
            calculate(rows)


if __name__ == "__main__":
    unittest.main()
