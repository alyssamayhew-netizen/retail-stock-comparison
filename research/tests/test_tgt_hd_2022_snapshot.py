import csv
import math
import statistics
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class TGTAndHD2022SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshots = read_csv("PILOT_2022_TGT_HD_SNAPSHOT_INPUTS.csv")
        cls.annual = read_csv("PILOT_2022_TGT_HD_ANNUAL_INPUTS.csv")

    def test_two_company_snapshots_use_pre_snapshot_filings_and_shares(self):
        self.assertEqual({row["ticker"] for row in self.snapshots}, {"TGT", "HD"})
        self.assertEqual(len(self.snapshots), 2)
        for row in self.snapshots:
            self.assertEqual(row["snapshot_date"], "2022-07-01")
            self.assertLessEqual(row["annual_filing_date"], row["snapshot_date"])
            self.assertLessEqual(row["shares_source_filing_date"], row["snapshot_date"])
            self.assertEqual(float(row["shares_used_for_market_cap"]), float(row["shares_outstanding_as_reported"]))

    def test_balance_sheet_inputs_and_sta_reconcile(self):
        expected = {
            "TGT": {
                "current_assets_usd_millions": 21573,
                "current_liabilities_usd_millions": 21747,
                "total_assets_usd_millions": 53811,
                "cash_usd_millions": 5911,
                "total_debt_candidate_usd_millions": 13720,
                "net_ppe_usd_millions": 28181,
                "sta": (6946 - 8625) / 53811,
            },
            "HD": {
                "current_assets_usd_millions": 29055,
                "current_liabilities_usd_millions": 28693,
                "total_assets_usd_millions": 71876,
                "cash_usd_millions": 2343,
                "total_debt_candidate_usd_millions": 40086,
                "net_ppe_usd_millions": 25199,
                "sta": (16433 - 16571) / 71876,
            },
        }
        for row in self.snapshots:
            values = expected[row["ticker"]]
            for field, value in values.items():
                self.assertTrue(math.isclose(float(row[field]), value, abs_tol=1e-9), (row["ticker"], field))
            self.assertEqual(row["sta_status"], "replicated_scaled_total_accruals_formula")
            self.assertEqual(row["debt_mapping_status"], "filing_debt_only_finance_lease_mapping_unverified")

    def test_four_year_fcf_and_margin_histories_are_complete(self):
        for ticker, assets in (("TGT", 53811), ("HD", 71876)):
            rows = [row for row in self.annual if row["ticker"] == ticker]
            self.assertEqual([row["fiscal_year"] for row in rows], ["2021", "2020", "2019", "2018"])
            self.assertEqual(len(rows), 4)
            for row in rows:
                revenue = float(row["total_revenue_usd_millions"])
                cost = float(row["cost_of_revenue_usd_millions"])
                fcf = float(row["operating_cash_flow_usd_millions"]) - float(row["capital_expenditures_usd_millions"])
                self.assertTrue(math.isclose(float(row["yahoo_equivalent_gross_profit_usd_millions"]), revenue - cost, abs_tol=1e-9))
                self.assertTrue(math.isclose(float(row["free_cash_flow_usd_millions"]), fcf, abs_tol=1e-9))
                self.assertTrue(math.isclose(float(row["gross_margin"]), (revenue - cost) / revenue, abs_tol=1e-10))
                self.assertLessEqual(row["source_10k_filing_date"], "2022-07-01")
            fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in rows)
            self.assertTrue(fcf_sum > 0)
            self.assertTrue(math.isclose(fcf_sum / assets, (19504 / 53811) if ticker == "TGT" else (51986 / 71876), abs_tol=1e-12))

    def test_debt_totals_are_components_not_operating_lease_liabilities(self):
        expected = {"TGT": 171 + 13549, "HD": 1035 + 2447 + 36604}
        for row in self.snapshots:
            self.assertEqual(float(row["total_debt_candidate_usd_millions"]), expected[row["ticker"]])
            self.assertEqual(float(row["noncontrolling_interest_usd_millions"]), 0)


if __name__ == "__main__":
    unittest.main()
