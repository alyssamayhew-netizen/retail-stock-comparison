import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class July2024SnapshotInputTests(unittest.TestCase):
    def test_six_unique_snapshot_rows_use_only_pre_snapshot_filings_and_shares(self):
        with (ROOT / "PILOT_2024_SNAPSHOT_INPUTS.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual({r["ticker"] for r in rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        self.assertEqual(len(rows), 6)
        for row in rows:
            with self.subTest(ticker=row["ticker"]):
                self.assertEqual(row["snapshot_date"], "2024-07-01")
                self.assertEqual(row["price_date"], "2024-07-01")
                self.assertLessEqual(row["annual_filing_date"], row["snapshot_date"])
                self.assertLessEqual(row["shares_as_of_date"], row["snapshot_date"])
                self.assertLessEqual(row["shares_source_filing_date"], row["snapshot_date"])
                self.assertAlmostEqual(
                    float(row["market_cap_usd_millions"]),
                    float(row["shares_used_for_market_cap"]) * float(row["close_usd"]) / 1_000_000,
                    places=7,
                )
                self.assertAlmostEqual(
                    float(row["sta"]),
                    (float(row["net_income_consolidated_usd_millions"]) - float(row["operating_cash_flow_usd_millions"])) / float(row["total_assets_usd_millions"]),
                    places=10,
                )
                self.assertAlmostEqual(
                    float(row["total_debt_candidate_usd_millions"]),
                    float(row["current_debt_and_capital_lease_obligation_usd_millions"]) + float(row["long_term_debt_and_capital_lease_obligation_usd_millions"]),
                    places=6,
                )

    def test_walmart_share_count_is_already_post_split(self):
        with (ROOT / "PILOT_2024_SNAPSHOT_INPUTS.csv").open(newline="", encoding="utf-8") as f:
            walmart = next(r for r in csv.DictReader(f) if r["ticker"] == "WMT")
        self.assertEqual(walmart["split_adjustment_ratio"], "1")
        self.assertEqual(walmart["shares_used_for_market_cap"], walmart["shares_outstanding_as_reported"])

if __name__ == "__main__":
    unittest.main()
