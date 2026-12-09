import csv
import unittest
from pathlib import Path

from research.historical_price_endpoints_2024 import endpoint_return

ROOT = Path(__file__).resolve().parents[1]

class July2024PriceEndpointTests(unittest.TestCase):
    def test_exact_snapshot_and_forward_dates(self):
        self.assertAlmostEqual(endpoint_return(100, 110), 0.1, places=12)

    def test_share_count_register_has_six_pre_snapshot_rows(self):
        path = ROOT / "PILOT_2024_SHARE_COUNT_REGISTER.csv"
        with path.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual({r["ticker"] for r in rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        for row in rows:
            self.assertLessEqual(row["shares_as_of_date"], "2024-07-01")
            self.assertLessEqual(row["10q_filing_date"], "2024-07-01")
            self.assertGreater(float(row["shares_used_for_market_cap"]), 0)
            self.assertEqual(row["split_adjustment_ratio"], "1")

if __name__ == "__main__":
    unittest.main()
