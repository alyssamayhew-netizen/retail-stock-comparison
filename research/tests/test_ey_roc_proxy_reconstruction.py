import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ey_roc_proxy_reconstruction import calculate


class EarningsYieldROCTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "PILOT_2025_EY_ROC_PROXY_INPUTS.csv").open(newline="", encoding="utf-8") as handle:
            cls.inputs = list(csv.DictReader(handle))
        cls.results = calculate(cls.inputs)

    def test_six_point_in_time_companies(self):
        self.assertEqual(len(self.results), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.results), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])

    def test_expected_ev_earnings_yield_and_roc(self):
        expected = {
            "WMT": (837560.264, 0.0350398667, 0.2853004365),
            "TGT": (59708.898, 0.094994, 0.179057),
            "HD": (419969.331, 0.051735, 0.730958),
            "LOW": (160263.466, 0.065305, 0.543688),
            "COST": (434459.677, 0.022808, 0.356259),
            "AZO": (72340.923, 0.052373, 0.793271),
        }
        for row in self.results:
            ev, ey, roc = expected[row["ticker"]]
            self.assertTrue(math.isclose(row["enterprise_value_usd_millions"], ev, abs_tol=0.01))
            self.assertTrue(math.isclose(row["earnings_yield"], ey, abs_tol=0.00001))
            self.assertTrue(math.isclose(row["roc"], roc, abs_tol=0.00001))

    def test_ev_uses_exact_original_cash_and_nwc_adjustment(self):
        by_ticker = {row["ticker"]: row for row in self.results}
        self.assertTrue(math.isclose(by_ticker["TGT"]["enterprise_value_usd_millions"], 59708.898, abs_tol=0.01))
        self.assertTrue(math.isclose(by_ticker["AZO"]["enterprise_value_usd_millions"], 72340.923, abs_tol=0.01))

    def test_nwc_must_reconcile(self):
        rows = [dict(row) for row in self.inputs]
        rows[0]["nwc_usd_millions"] = "0"
        with self.assertRaises(ValueError):
            calculate(rows)

    def test_duplicate_ticker_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(self.inputs + [self.inputs[0]])


if __name__ == "__main__":
    unittest.main()
