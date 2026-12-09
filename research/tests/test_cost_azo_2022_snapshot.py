import csv
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class CostcoAndAutoZone2022SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshots = {
            row["ticker"]: row
            for row in read_csv("PILOT_2022_COST_SNAPSHOT_INPUTS.csv")
            + read_csv("PILOT_2022_AZO_SNAPSHOT_INPUTS.csv")
        }
        cls.annual = read_csv("PILOT_2022_COST_ANNUAL_INPUTS.csv") + read_csv("PILOT_2022_AZO_ANNUAL_INPUTS.csv")

    def test_point_in_time_filings_and_share_counts_precede_snapshot(self):
        self.assertEqual(set(self.snapshots), {"COST", "AZO"})
        expected_shares = {"COST": 442962949, "AZO": 19487599}
        for ticker, row in self.snapshots.items():
            self.assertEqual(row["snapshot_date"], "2022-07-01")
            self.assertLessEqual(row["annual_filing_date"], row["snapshot_date"])
            self.assertLessEqual(row["shares_source_filing_date"], row["snapshot_date"])
            self.assertEqual(float(row["shares_used_for_market_cap"]), expected_shares[ticker])

    def test_balance_sheet_inputs_and_sta_reconcile(self):
        expected = {
            "COST": {
                "current_assets_usd_millions": 29505,
                "current_liabilities_usd_millions": 29441,
                "total_assets_usd_millions": 59268,
                "cash_usd_millions": 11258,
                "total_debt_candidate_usd_millions": 8584,
                "net_ppe_usd_millions": 23492,
                "sta": (5079 - 8958) / 59268,
            },
            "AZO": {
                "current_assets_usd_millions": 6415.303,
                "current_liabilities_usd_millions": 7369.754,
                "total_assets_usd_millions": 14516.199,
                "cash_usd_millions": 1171.335,
                "total_debt_candidate_usd_millions": 5269.820,
                "net_ppe_usd_millions": 4856.891,
                "sta": (2170.314 - 3518.543) / 14516.199,
            },
        }
        for ticker, values in expected.items():
            row = self.snapshots[ticker]
            for field, value in values.items():
                self.assertTrue(math.isclose(float(row[field]), value, abs_tol=1e-9), (ticker, field))

    def test_four_year_fcf_and_gross_profit_histories_reconcile(self):
        expected_years = ["2021", "2020", "2019", "2018"]
        expected_fcf = {"COST": 17584.0, "AZO": 8350.103}
        expected_assets = {"COST": 59268.0, "AZO": 14516.199}
        for ticker in ("COST", "AZO"):
            rows = [row for row in self.annual if row["ticker"] == ticker]
            self.assertEqual([row["fiscal_year"] for row in rows], expected_years)
            self.assertEqual(len(rows), 4)
            for row in rows:
                revenue = float(row["total_revenue_usd_millions"])
                cost = float(row["cost_of_revenue_usd_millions"])
                fcf = float(row["operating_cash_flow_usd_millions"]) - float(row["capital_expenditures_usd_millions"])
                self.assertTrue(math.isclose(float(row["yahoo_equivalent_gross_profit_usd_millions"]), revenue - cost, abs_tol=1e-9))
                self.assertTrue(math.isclose(float(row["free_cash_flow_usd_millions"]), fcf, abs_tol=1e-9))
                self.assertTrue(math.isclose(float(row["gross_margin"]), (revenue - cost) / revenue, abs_tol=1e-10))
                self.assertLessEqual(row["source_10k_filing_date"], "2022-07-01")
            total_fcf = sum(float(row["free_cash_flow_usd_millions"]) for row in rows)
            self.assertTrue(math.isclose(total_fcf, expected_fcf[ticker], abs_tol=1e-9))
            self.assertGreater(total_fcf / expected_assets[ticker], 0)

    def test_costco_debt_components_include_finance_leases_but_exclude_operating_leases(self):
        row = self.snapshots["COST"]
        self.assertEqual(float(row["current_debt_and_capital_lease_obligation_usd_millions"]), 41 + 799 + 72)
        self.assertEqual(float(row["long_term_debt_and_capital_lease_obligation_usd_millions"]), 6692 + 980)
        self.assertEqual(float(row["total_debt_candidate_usd_millions"]), 8584)
        self.assertEqual(float(self.snapshots["AZO"]["total_debt_candidate_usd_millions"]), 5269.820)


if __name__ == "__main__":
    unittest.main()
