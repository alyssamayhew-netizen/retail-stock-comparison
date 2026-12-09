import csv
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class WMT2022SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = read_csv("PILOT_2022_WMT_SNAPSHOT_INPUTS.csv")
        cls.annual = read_csv("PILOT_2022_WMT_ANNUAL_INPUTS.csv")

    def test_one_walmart_snapshot_and_pre_snapshot_filing_dates(self):
        self.assertEqual(len(self.snapshot), 1)
        row = self.snapshot[0]
        self.assertEqual(row["ticker"], "WMT")
        self.assertEqual(row["snapshot_date"], "2022-07-01")
        self.assertLessEqual(row["annual_filing_date"], row["snapshot_date"])
        self.assertLessEqual(row["shares_source_filing_date"], row["snapshot_date"])
        self.assertEqual(row["shares_outstanding_as_of_date"], "2741150050")
        self.assertEqual(row["shares_as_of_date"], "2022-06-01")

    def test_four_annual_observations_are_available_before_snapshot(self):
        self.assertEqual([row["fiscal_year"] for row in self.annual], ["2022", "2021", "2020", "2019"])
        self.assertEqual(len(self.annual), 4)
        for row in self.annual:
            self.assertLessEqual(row["source_10k_filing_date"], "2022-07-01")

    def test_cfoa_uses_four_annual_fcf_values_and_latest_annual_assets(self):
        fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in self.annual)
        assets = float(self.snapshot[0]["total_assets_usd_millions"])
        self.assertEqual(fcf_sum, 68844.0)
        self.assertTrue(math.isclose(fcf_sum / assets, 0.2811565792697868, abs_tol=1e-12))

    def test_margin_stability_and_growth_reconstruction(self):
        margins = [float(row["gross_margin"]) for row in self.annual]
        mean_margin = sum(margins) / len(margins)
        sample_std = math.sqrt(sum((value - mean_margin) ** 2 for value in margins) / (len(margins) - 1))
        ms = mean_margin / sample_std
        mg = math.prod(margins[i] / margins[i + 1] for i in range(3)) ** (1 / 3) - 1
        self.assertTrue(math.isclose(ms, 122.14944423763734, rel_tol=1e-10))
        self.assertTrue(math.isclose(mg, 0.00001327077153612, rel_tol=1e-8, abs_tol=1e-12))

    def test_split_adjusted_market_cap_uses_matching_share_units(self):
        row = self.snapshot[0]
        shares = float(row["shares_outstanding_as_of_date"]) * float(row["split_adjustment_ratio"])
        price = float(row["close_split_adjusted_usd"])
        market_cap = shares * price / 1_000_000
        self.assertEqual(shares, 8223450150.0)
        self.assertTrue(math.isclose(market_cap, 319398.803826, abs_tol=1e-6))
        self.assertTrue(math.isclose(market_cap, float(row["market_cap_usd_millions"]), abs_tol=1e-6))

    def test_finance_lease_obligations_are_preserved_as_separate_inputs(self):
        row = self.snapshot[0]
        self.assertEqual(float(row["current_finance_lease_obligations_usd_millions"]), 511.0)
        self.assertEqual(float(row["long_term_finance_lease_obligations_usd_millions"]), 4243.0)
        self.assertEqual(row["price_status"], "provisional_split_adjusted_close")
        self.assertEqual(row["market_cap_status"], "provisional_uses_price_and_split_adjusted_shares")


if __name__ == "__main__":
    unittest.main()
