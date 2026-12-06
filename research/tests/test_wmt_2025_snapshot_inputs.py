import csv
import math
import statistics
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ANNUAL_FILE = ROOT / "WMT_2025_ANNUAL_INPUTS.csv"
SNAPSHOT_FILE = ROOT / "WMT_2025_SNAPSHOT_INPUTS.csv"


def read_one(path):
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 1:
        raise AssertionError(f"Expected one row in {path.name}, got {len(rows)}")
    return rows[0]


class Walmart2025SnapshotInputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ANNUAL_FILE.open(newline="", encoding="utf-8") as handle:
            cls.annual = list(csv.DictReader(handle))
        cls.snapshot = read_one(SNAPSHOT_FILE)

    def test_annual_series_has_four_filed_years_in_order(self):
        self.assertEqual([int(row["fiscal_year"]) for row in self.annual], [2025, 2024, 2023, 2022])
        self.assertEqual(len(self.annual), 4)
        for row in self.annual:
            self.assertAlmostEqual(
                float(row["gross_profit_usd_millions"]),
                float(row["net_sales_usd_millions"]) - float(row["cost_of_sales_usd_millions"]),
                places=6,
            )
            self.assertAlmostEqual(
                float(row["free_cash_flow_usd_millions"]),
                float(row["operating_cash_flow_usd_millions"]) - float(row["capex_usd_millions"]),
                places=6,
            )

    def test_point_in_time_inputs_precede_snapshot(self):
        self.assertEqual(self.snapshot["snapshot_date"], "2025-07-01")
        self.assertLessEqual(self.snapshot["annual_filing_date"], self.snapshot["snapshot_date"])
        self.assertLessEqual(self.snapshot["share_count_as_of_date"], self.snapshot["snapshot_date"])
        self.assertEqual(self.snapshot["price_date"], self.snapshot["snapshot_date"])

    def test_four_year_cfoa_reconciles(self):
        fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in self.annual)
        oldest_assets = float(self.annual[-1]["total_assets_usd_millions"])
        result = fcf_sum / oldest_assets
        self.assertEqual(fcf_sum, 50839.0)
        self.assertTrue(math.isclose(result, 0.20762476517193498, abs_tol=1e-12))

    def test_margin_stability_and_growth_reconcile(self):
        margins = [
            float(row["gross_profit_usd_millions"]) / float(row["net_sales_usd_millions"])
            for row in self.annual
        ]
        ms = statistics.mean(margins) / statistics.stdev(margins)
        mg = math.prod(margins[i] / margins[i + 1] for i in range(3)) ** (1 / 3) - 1
        self.assertTrue(math.isclose(ms, 55.4726517217735, abs_tol=1e-10))
        self.assertTrue(math.isclose(mg, -0.0042096540958166395, abs_tol=1e-12))

    def test_candidate_market_and_valuation_inputs_reconcile(self):
        row = self.snapshot
        close = float(row["close_split_adjusted_usd"])
        shares = int(row["shares_outstanding"])
        market_cap_m = close * shares / 1_000_000
        debt = (
            float(row["short_term_borrowings_usd_millions"])
            + float(row["current_maturities_long_term_debt_usd_millions"])
            + float(row["long_term_debt_usd_millions"])
        )
        cash = float(row["cash_usd_millions"])
        total_equity = float(row["total_equity_gross_minority_usd_millions"])
        common_equity = float(row["common_stock_equity_usd_millions"])
        assets = float(row["total_assets_usd_millions"])
        ebit_proxy = float(row["operating_income_usd_millions"])
        ev = market_cap_m + debt - cash
        invested_capital = debt + total_equity - cash
        self.assertTrue(math.isclose(market_cap_m, 783996.2644705237, abs_tol=1e-6))
        self.assertTrue(math.isclose(debt, 39067.0, abs_tol=1e-9))
        self.assertTrue(math.isclose(common_equity / market_cap_m, 0.11608856333195178, abs_tol=1e-12))
        self.assertTrue(math.isclose(ebit_proxy / ev, 0.036052890773848864, abs_tol=1e-12))
        self.assertTrue(math.isclose(ebit_proxy / invested_capital, 0.23026888765094036, abs_tol=1e-12))
        self.assertTrue(math.isclose((debt + total_equity - cash) / assets, 0.4886493905828857, abs_tol=1e-12))


if __name__ == "__main__":
    unittest.main()
