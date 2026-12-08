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
                float(row["sec_reported_gross_profit_usd_millions"]),
                float(row["net_sales_usd_millions"]) - float(row["cost_of_sales_usd_millions"]),
                places=6,
            )
            self.assertAlmostEqual(
                float(row["yahoo_gross_profit_usd_millions"]),
                float(row["total_revenue_usd_millions"]) - float(row["cost_of_sales_usd_millions"]),
                places=6,
            )
            self.assertGreaterEqual(
                float(row["total_revenue_usd_millions"]),
                float(row["net_sales_usd_millions"]),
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

    def test_four_year_cfoa_uses_latest_reported_total_assets(self):
        fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in self.annual)
        latest_assets = float(self.snapshot["total_assets_usd_millions"])
        result = fcf_sum / latest_assets
        self.assertEqual(fcf_sum, 50839.0)
        self.assertEqual(latest_assets, 260823.0)
        self.assertTrue(math.isclose(result, 0.19491762612959745, abs_tol=1e-12))

    def test_cfoa_does_not_use_oldest_year_assets(self):
        fcf_sum = sum(float(row["free_cash_flow_usd_millions"]) for row in self.annual)
        oldest_assets = float(self.annual[-1]["total_assets_usd_millions"])
        incorrect_result = fcf_sum / oldest_assets
        self.assertTrue(math.isclose(incorrect_result, 0.20762476517193498, abs_tol=1e-12))
        self.assertNotAlmostEqual(incorrect_result, 0.19491762612959745, places=8)

    def test_corrected_snoa_earnings_yield_and_roc(self):
        row = self.snapshot
        assets = float(row["total_assets_usd_millions"])
        cash = float(row["cash_usd_millions"])
        current_assets = float(row["current_assets_usd_millions"])
        current_liabilities = float(row["current_liabilities_usd_millions"])
        short_debt = (
            float(row["short_term_borrowings_usd_millions"])
            + float(row["current_maturities_long_term_debt_usd_millions"])
        )
        long_debt = float(row["long_term_debt_usd_millions"])
        minority = float(row["noncontrolling_interest_usd_millions"])
        preferred = float(row["preferred_stock_usd_millions"])
        common_equity = float(row["common_stock_equity_usd_millions"])
        net_ppe = float(row["net_ppe_usd_millions"])
        ebit = float(row["operating_income_usd_millions"])
        nwc = current_assets - current_liabilities
        total_debt = short_debt + long_debt
        market_cap = float(row["close_split_adjusted_usd"]) * int(row["shares_outstanding"]) / 1_000_000

        snoa = ((assets - cash) - (assets - short_debt - long_debt - minority - preferred - common_equity)) / assets
        enterprise_value = market_cap + total_debt - (cash + current_assets - current_liabilities) + preferred + minority
        earnings_yield = ebit / enterprise_value
        roc = ebit / (net_ppe + nwc)

        self.assertTrue(math.isclose(snoa, 0.4886493905828857, abs_tol=1e-12))
        self.assertTrue(math.isclose(enterprise_value, 837560.2644705237, abs_tol=1e-6))
        self.assertTrue(math.isclose(earnings_yield, 0.035039866675806046, abs_tol=1e-12))
        self.assertTrue(math.isclose(roc, 0.2853004364859479, abs_tol=1e-12))

    def test_book_to_market_reconciles(self):
        row = self.snapshot
        market_cap = float(row["close_split_adjusted_usd"]) * int(row["shares_outstanding"]) / 1_000_000
        result = float(row["common_stock_equity_usd_millions"]) / market_cap
        self.assertTrue(math.isclose(result, 0.11608856333195178, abs_tol=1e-12))

    def test_margin_stability_and_growth_match_original_yahoo_fields(self):
        margins = [
            float(row["yahoo_gross_profit_usd_millions"]) / float(row["total_revenue_usd_millions"])
            for row in self.annual
        ]
        ms = statistics.mean(margins) / statistics.stdev(margins)
        adjacent_growth_ratios = [
            newer / older for newer, older in zip(margins[:-1], margins[1:])
        ]
        mg = math.prod(adjacent_growth_ratios) ** (1 / len(adjacent_growth_ratios)) - 1

        self.assertTrue(math.isclose(ms, 56.359721512447194, abs_tol=1e-12))
        self.assertTrue(math.isclose(mg, -0.0033001840843416286, abs_tol=1e-12))


if __name__ == "__main__":
    unittest.main()
