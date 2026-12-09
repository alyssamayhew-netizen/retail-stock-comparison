import csv
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class Lowes2022SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = read_csv("PILOT_2022_LOW_SNAPSHOT_INPUTS.csv")[0]
        cls.annual = read_csv("PILOT_2022_LOW_ANNUAL_INPUTS.csv")

    def test_point_in_time_filing_and_share_count_precede_snapshot(self):
        self.assertEqual(self.snapshot["ticker"], "LOW")
        self.assertEqual(self.snapshot["snapshot_date"], "2022-07-01")
        self.assertLessEqual(self.snapshot["annual_filing_date"], self.snapshot["snapshot_date"])
        self.assertLessEqual(self.snapshot["shares_source_filing_date"], self.snapshot["snapshot_date"])
        self.assertEqual(self.snapshot["shares_as_of_date"], "2022-05-24")
        self.assertEqual(float(self.snapshot["shares_used_for_market_cap"]), 639128830)

    def test_balance_sheet_and_sta_reconcile(self):
        expected = {
            "current_assets_usd_millions": 20060,
            "current_liabilities_usd_millions": 19668,
            "total_assets_usd_millions": 44640,
            "cash_usd_millions": 1133,
            "total_debt_candidate_usd_millions": 24727,
            "net_ppe_usd_millions": 19071,
            "sta": (8442 - 10113) / 44640,
        }
        for field, value in expected.items():
            self.assertTrue(math.isclose(float(self.snapshot[field]), value, abs_tol=1e-9), field)

    def test_four_year_fcf_and_gross_margin_history_reconciles(self):
        self.assertEqual([row["fiscal_year"] for row in self.annual], ["2021", "2020", "2019", "2018"])
        for row in self.annual:
            revenue = float(row["total_revenue_usd_millions"])
            cost = float(row["cost_of_revenue_usd_millions"])
            self.assertTrue(math.isclose(float(row["gross_margin"]), (revenue - cost) / revenue, abs_tol=1e-10))
            self.assertTrue(math.isclose(
                float(row["free_cash_flow_usd_millions"]),
                float(row["operating_cash_flow_usd_millions"]) - float(row["capital_expenditures_usd_millions"]),
                abs_tol=1e-9,
            ))
            self.assertLessEqual(row["source_10k_filing_date"], "2022-07-01")
        fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in self.annual)
        self.assertEqual(fcf_sum, 25349)
        self.assertTrue(math.isclose(fcf_sum / 44640, 0.5678539426523298, abs_tol=1e-12))


if __name__ == "__main__":
    unittest.main()
