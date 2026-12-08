import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bm_reconstruction import calculate


class BMReconstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "PILOT_2025_BM_INPUTS.csv").open(newline="", encoding="utf-8") as handle:
            cls.inputs = list(csv.DictReader(handle))
        cls.results = calculate(cls.inputs)

    def test_six_companies_and_pre_snapshot_shares(self):
        self.assertEqual(len(self.results), 6)
        self.assertEqual(sorted(row["ticker"] for row in self.results), ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])
        for row in self.results:
            self.assertLessEqual(row["shares_as_of_date"], row["snapshot_date"])
            self.assertEqual(row["snapshot_date"], "2025-07-01")

    def test_market_caps_and_book_to_market(self):
        expected = {
            "WMT": (783996.264, 0.116089),
            "TGT": (47185.898, 0.310813),
            "HD": (371267.331, 0.017885),
            "LOW": (128138.466, -0.111060),
            "COST": (437250.677, 0.054024),
            "AZO": (62207.230, -0.076351),
        }
        for row in self.results:
            cap, bm = expected[row["ticker"]]
            self.assertTrue(math.isclose(row["market_cap_usd_millions"], cap, abs_tol=0.01))
            self.assertTrue(math.isclose(row["book_to_market"], bm, abs_tol=0.00001))

    def test_negative_equity_is_preserved(self):
        by_ticker = {row["ticker"]: row for row in self.results}
        self.assertLess(by_ticker["LOW"]["book_to_market"], 0)
        self.assertLess(by_ticker["AZO"]["book_to_market"], 0)

    def test_duplicate_ticker_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(self.inputs + [self.inputs[0]])

    def test_post_snapshot_share_count_is_rejected(self):
        rows = [dict(row) for row in self.inputs]
        rows[0]["shares_as_of_date"] = "2025-07-02"
        with self.assertRaises(ValueError):
            calculate(rows)


if __name__ == "__main__":
    unittest.main()
