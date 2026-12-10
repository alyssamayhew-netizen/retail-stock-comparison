import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class July2023SnapshotInputsTests(unittest.TestCase):
    def test_six_company_snapshot_coverage_and_dates(self):
        data = rows("PILOT_2023_SNAPSHOT_INPUTS.csv")
        self.assertEqual(len(data), 6)
        self.assertEqual({r["ticker"] for r in data}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        for r in data:
            self.assertEqual(r["snapshot_date"], "2023-07-01")
            self.assertEqual(r["price_date"], "2023-07-03")
            self.assertEqual(r["shares_source_filing_date"] <= "2023-07-01", True)
            self.assertEqual(r["annual_filing_date"] <= "2023-07-01", True)

    def test_market_caps_reconcile_to_price_and_adjusted_shares(self):
        for r in rows("PILOT_2023_SNAPSHOT_INPUTS.csv"):
            expected = float(r["close_usd"]) * float(r["shares_used_for_market_cap"]) / 1_000_000
            self.assertAlmostEqual(float(r["market_cap_usd_millions"]), expected, places=6)

    def test_sta_reconciles_to_reported_inputs(self):
        for r in rows("PILOT_2023_SNAPSHOT_INPUTS.csv"):
            expected = (
                float(r["net_income_consolidated_usd_millions"])
                - float(r["operating_cash_flow_usd_millions"])
            ) / float(r["total_assets_usd_millions"])
            self.assertAlmostEqual(float(r["sta"]), expected, places=10)

    def test_walmart_split_adjustment_is_applied(self):
        wmt = next(r for r in rows("PILOT_2023_SNAPSHOT_INPUTS.csv") if r["ticker"] == "WMT")
        self.assertEqual(float(wmt["split_adjustment_ratio"]), 3)
        self.assertEqual(
            int(wmt["shares_used_for_market_cap"]),
            int(wmt["shares_outstanding_as_reported"]) * 3,
        )

    def test_adjusted_price_endpoint_file_has_all_seven_symbols(self):
        prices = rows("PILOT_2023_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv")
        self.assertEqual({r["ticker"] for r in prices}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY"})
        for r in prices:
            self.assertEqual(r["start_date"], "2023-07-03")
            self.assertEqual(r["end_date"], "2024-07-01")
            self.assertGreater(float(r["start_adj_close"]), 0)
            self.assertGreater(float(r["end_adj_close"]), 0)


if __name__ == "__main__":
    unittest.main()
