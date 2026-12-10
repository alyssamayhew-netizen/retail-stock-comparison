import csv
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cfoa_reconstruction import calculate


class CFOAReconstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "PILOT_2025_CFOA_INPUTS.csv").open(newline="", encoding="utf-8") as handle:
            cls.inputs = list(csv.DictReader(handle))
        cls.results = calculate(cls.inputs)

    def test_six_companies_have_four_annual_fcf_observations(self):
        self.assertEqual(len(self.inputs), 24)
        tickers = sorted({row["ticker"] for row in self.inputs})
        self.assertEqual(tickers, ["AZO", "COST", "HD", "LOW", "TGT", "WMT"])
        for ticker in tickers:
            rows = [row for row in self.inputs if row["ticker"] == ticker]
            self.assertEqual(len(rows), 4)
            years = [int(row["fiscal_year"]) for row in rows]
            self.assertEqual(years, sorted(years, reverse=True))
            for row in rows:
                self.assertTrue(math.isclose(
                    float(row["free_cash_flow_usd_millions"]),
                    float(row["operating_cash_flow_usd_millions"]) - float(row["capital_expenditures_usd_millions"]),
                    abs_tol=1e-9,
                ))
                self.assertLessEqual(row["latest_annual_filing_date"], "2025-07-01")

    def test_expected_cfoa_results(self):
        expected = {
            "AZO": (9511.071, 17176.538, 0.5537245631209),
            "COST": (22245.0, 69831.0, 0.3185547965803),
            "HD": (59772.0, 96119.0, 0.6218541599476),
            "LOW": (28894.0, 43102.0, 0.6703633242077),
            "TGT": (9616.0, 57769.0, 0.1664560577472),
            "WMT": (50839.0, 260823.0, 0.1949176261296),
        }
        self.assertEqual(len(self.results), 6)
        for row in self.results:
            fcf_sum, assets, ratio = expected[row["ticker"]]
            self.assertTrue(math.isclose(row["four_year_fcf_sum_usd_millions"], fcf_sum, abs_tol=1e-6))
            self.assertTrue(math.isclose(row["latest_annual_total_assets_usd_millions"], assets, abs_tol=1e-6))
            self.assertTrue(math.isclose(row["cfoa"], ratio, abs_tol=1e-10))

    def test_missing_or_extra_year_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(self.inputs[:-1])


if __name__ == "__main__":
    unittest.main()
