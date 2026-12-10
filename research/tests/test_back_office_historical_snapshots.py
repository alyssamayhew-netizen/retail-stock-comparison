import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT.parent / "pages" / "2_The_Back_Office.py"


class BackOfficeHistoricalSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "HARMONIZED_FACTOR_RESULTS.csv").open(newline="", encoding="utf-8") as f:
            cls.factors = list(csv.DictReader(f))
        with (ROOT / "HARMONIZED_STRATEGY_COMPARISON.csv").open(newline="", encoding="utf-8") as f:
            cls.strategies = list(csv.DictReader(f))
        cls.page = PAGE.read_text(encoding="utf-8")

    def test_harmonized_data_has_four_complete_snapshots(self):
        dates = {"2022-07-01", "2023-07-01", "2024-07-01", "2025-07-01"}
        self.assertEqual({r["snapshot_date"] for r in self.factors}, dates)
        self.assertEqual(len(self.factors), 24)
        self.assertEqual(len(self.strategies), 16)
        for date in dates:
            companies = [r for r in self.factors if r["snapshot_date"] == date]
            strategies = [r for r in self.strategies if r["snapshot_date"] == date]
            self.assertEqual(len(companies), 6)
            self.assertEqual({r["ticker"] for r in companies}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
            self.assertEqual({r["strategy"] for r in strategies}, {"Risk", "Valuation", "Quality", "Overall"})

    def test_back_office_reads_harmonized_files_and_offers_all_years(self):
        self.assertIn('research/HARMONIZED_FACTOR_RESULTS.csv', self.page)
        self.assertIn('research/HARMONIZED_STRATEGY_COMPARISON.csv', self.page)
        self.assertIn('"2022"', self.page)
        self.assertIn('"2023"', self.page)
        self.assertIn('"2024"', self.page)
        self.assertIn('"2025"', self.page)
        self.assertIn("Compare all four years", self.page)
        self.assertNotIn("PILOT_2025_FULL_FACTOR_RESULTS.csv", self.page)
        self.assertNotIn("PILOT_2025_CATEGORY_STRATEGY_COMPARISON.csv", self.page)

    def test_strategy_returns_match_company_returns(self):
        for row in self.strategies:
            selected = row["selected_tickers"].split(";")
            company_rows = [
                r for r in self.factors
                if r["snapshot_date"] == row["snapshot_date"] and r["ticker"] in selected
            ]
            self.assertEqual(len(company_rows), 3)
            calculated = sum(float(r["forward_return_pct"]) for r in company_rows) / 3
            self.assertAlmostEqual(calculated, float(row["portfolio_return_pct"]), places=7)


if __name__ == "__main__":
    unittest.main()
