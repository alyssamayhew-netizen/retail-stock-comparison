import csv
import math
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PILOT_FILE = ROOT / "YAHOO_PRICE_PILOT_2025_2026.csv"
EXPECTED_TICKERS = {"WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY"}


class YahooPricePilotArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with PILOT_FILE.open(newline="", encoding="utf-8") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_exact_seven_symbols_and_no_duplicates(self):
        tickers = [row["ticker"] for row in self.rows]
        self.assertEqual(set(tickers), EXPECTED_TICKERS)
        self.assertEqual(len(tickers), len(EXPECTED_TICKERS))

    def test_all_observations_use_exact_requested_dates(self):
        for row in self.rows:
            with self.subTest(ticker=row["ticker"]):
                self.assertEqual(row["requested_start_date"], "2025-07-01")
                self.assertEqual(row["observed_start_date"], "2025-07-01")
                self.assertEqual(row["requested_end_date"], "2026-07-01")
                self.assertEqual(row["observed_end_date"], "2026-07-01")
                self.assertEqual(int(row["daily_rows"]), 259)
                self.assertGreater(float(row["start_close"]), 0.0)
                self.assertGreater(float(row["end_close"]), 0.0)

    def test_returns_reconcile_to_adjusted_close_endpoints(self):
        for row in self.rows:
            with self.subTest(ticker=row["ticker"]):
                start = float(row["start_adjusted_close"])
                end = float(row["end_adjusted_close"])
                recorded = float(row["adjusted_return_pct"])
                calculated = (end / start - 1.0) * 100.0
                self.assertTrue(math.isclose(recorded, calculated, abs_tol=0.0001))

    def test_dividends_are_not_added_twice(self):
        for row in self.rows:
            with self.subTest(ticker=row["ticker"]):
                self.assertIn("Adj Close ratio", row["return_convention"])
                self.assertEqual(int(row["split_events"]), 0)
                # Event amounts are diagnostics; the return is computed only
                # from Adj Close endpoints, never by adding dividends again.
                self.assertGreaterEqual(float(row["dividend_amount_sum_usd_per_share"]), 0.0)


if __name__ == "__main__":
    unittest.main()
