import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TICKERS = ("WMT", "TGT", "HD", "LOW", "COST", "AZO")

class July2024AnnualInputTests(unittest.TestCase):
    def test_all_six_companies_have_four_point_in_time_years(self):
        for ticker in TICKERS:
            path = ROOT / f"PILOT_2024_{ticker}_ANNUAL_INPUTS.csv"
            with self.subTest(ticker=ticker), path.open(newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
                self.assertEqual(len(rows), 4)
                self.assertEqual(len({r["fiscal_year"] for r in rows}), 4)
                self.assertEqual(rows, sorted(rows, key=lambda r: int(r["fiscal_year"]), reverse=True))
                for row in rows:
                    self.assertLessEqual(row["source_10k_filing_date"], "2024-07-01")
                    self.assertGreater(float(row["total_revenue_usd_millions"]), 0)
                    self.assertAlmostEqual(
                        float(row["free_cash_flow_usd_millions"]),
                        float(row["operating_cash_flow_usd_millions"]) - float(row["capital_expenditures_usd_millions"]),
                        places=6,
                    )
                    self.assertAlmostEqual(
                        float(row["gross_margin"]),
                        float(row["yahoo_equivalent_gross_profit_usd_millions"]) / float(row["total_revenue_usd_millions"]),
                        places=9,
                    )

if __name__ == "__main__":
    unittest.main()
