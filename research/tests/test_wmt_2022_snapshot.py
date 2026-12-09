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
        cls.prices = read_csv("PILOT_2022_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv")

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

    def test_market_cap_uses_same_date_share_and_price_units(self):
        row = self.snapshot[0]
        shares = float(row["shares_outstanding_as_of_date"]) * float(row["split_adjustment_ratio"])
        price = float(row["close_usd"])
        market_cap = shares * price / 1_000_000
        self.assertEqual(shares, 8223450150.0)
        self.assertTrue(math.isclose(price, 40.87666702270508, abs_tol=1e-10))
        self.assertTrue(math.isclose(market_cap, 336147.233559, abs_tol=1e-6))
        self.assertTrue(math.isclose(market_cap, float(row["market_cap_usd_millions"]), abs_tol=1e-6))
        self.assertEqual(row["price_status"], "split_adjusted_close_excludes_dividends")

    def test_yahoo_debt_and_capital_lease_field_mapping(self):
        row = self.snapshot[0]
        current = 410 + 2803 + 511
        long_term = 34864 + 4243
        self.assertEqual(current, 3724)
        self.assertEqual(long_term, 39107)
        self.assertEqual(float(row["current_debt_and_capital_lease_obligation_usd_millions"]), current)
        self.assertEqual(float(row["long_term_debt_and_capital_lease_obligation_usd_millions"]), long_term)
        self.assertEqual(float(row["total_debt_candidate_usd_millions"]), current + long_term)
        self.assertEqual(row["debt_mapping_status"], "filing_components_mapped_to_yahoo_capital_lease_fields")

    def test_sta_matches_scaled_total_accruals_definition(self):
        row = self.snapshot[0]
        sta = (
            float(row["net_income_consolidated_usd_millions"])
            - float(row["operating_cash_flow_usd_millions"])
        ) / float(row["total_assets_usd_millions"])
        self.assertTrue(math.isclose(sta, -0.04182389937106918, abs_tol=1e-12))
        self.assertTrue(math.isclose(sta, float(row["sta"]), abs_tol=1e-12))

    def test_adjusted_price_endpoints_use_same_dates_and_total_return_convention(self):
        self.assertEqual({row["ticker"] for row in self.prices}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY"})
        for row in self.prices:
            self.assertEqual(row["start_date"], "2022-07-01")
            self.assertEqual(row["end_date"], "2023-07-03")
            calculated = (
                float(row["end_adj_close"]) / float(row["start_adj_close"]) - 1
            ) * 100
            self.assertTrue(math.isclose(calculated, float(row["total_return_pct"]), abs_tol=1e-10))
            self.assertEqual(row["dividend_and_split_adjustment_included"], "True")
            self.assertEqual(row["separate_dividends_added"], "False")
        wmt = next(row for row in self.prices if row["ticker"] == "WMT")
        spy = next(row for row in self.prices if row["ticker"] == "SPY")
        self.assertTrue(math.isclose(float(wmt["total_return_pct"]), 31.085383541965818, abs_tol=1e-10))
        self.assertTrue(math.isclose(float(spy["total_return_pct"]), 18.307892395214797, abs_tol=1e-10))

    def test_finance_leases_included_but_operating_leases_not_mapped_as_debt(self):
        row = self.snapshot[0]
        self.assertEqual(float(row["current_finance_lease_obligations_usd_millions"]), 511.0)
        self.assertEqual(float(row["long_term_finance_lease_obligations_usd_millions"]), 4243.0)
        self.assertEqual(row["debt_mapping_status"], "filing_components_mapped_to_yahoo_capital_lease_fields")


if __name__ == "__main__":
    unittest.main()
