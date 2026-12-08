import csv
import datetime as dt
import math
import statistics
import unittest
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "PILOT_2025_MS_MG_INPUTS.csv"
RESULT_FILE = ROOT / "PILOT_2025_MS_MG_RESULTS.csv"
SNAPSHOT = dt.date(2025, 7, 1)


class PilotMarginFactorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with INPUT_FILE.open(newline="", encoding="utf-8") as handle:
            cls.rows = list(csv.DictReader(handle))
        with RESULT_FILE.open(newline="", encoding="utf-8") as handle:
            cls.results = {r["ticker"]: r for r in csv.DictReader(handle)}

    def test_six_companies_four_annual_observations_each(self):
        by_ticker = defaultdict(list)
        for row in self.rows:
            by_ticker[row["ticker"]].append(row)
        self.assertEqual(set(by_ticker), {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        for ticker, rows in by_ticker.items():
            self.assertEqual(len(rows), 4, ticker)
            self.assertEqual(len({r["fiscal_year"] for r in rows}), 4, ticker)

    def test_all_filings_precede_snapshot(self):
        for row in self.rows:
            filed = dt.date.fromisoformat(row["filing_date"])
            self.assertLessEqual(filed, SNAPSHOT, row)

    def test_yahoo_gross_profit_field_reconstruction(self):
        for row in self.rows:
            revenue = float(row["total_revenue_usd_millions"])
            cost = float(row["cost_of_revenue_usd_millions"])
            gross_profit = float(row["yahoo_gross_profit_usd_millions"])
            margin = float(row["yahoo_gross_margin"])
            self.assertGreater(revenue, 0)
            self.assertTrue(math.isclose(gross_profit, revenue - cost, abs_tol=1e-8))
            self.assertTrue(math.isclose(margin, gross_profit / revenue, abs_tol=1e-10))

    def test_ms_and_mg_recompute_from_four_margins(self):
        by_ticker = defaultdict(list)
        for row in self.rows:
            by_ticker[row["ticker"]].append(row)
        for ticker, rows in by_ticker.items():
            rows.sort(key=lambda r: int(r["fiscal_year"]), reverse=True)
            margins = [float(r["yahoo_gross_margin"]) for r in rows]
            ms = statistics.mean(margins) / statistics.stdev(margins)
            ratios = [newer / older for newer, older in zip(margins[:-1], margins[1:])]
            mg = math.prod(ratios) ** (1 / len(ratios)) - 1
            result = self.results[ticker]
            self.assertEqual(int(result["observation_count"]), 4)
            self.assertTrue(math.isclose(ms, float(result["ms"]), abs_tol=1e-10), ticker)
            self.assertTrue(math.isclose(mg, float(result["mg"]), abs_tol=1e-10), ticker)

    def test_walmart_result_uses_yahoo_gross_profit_not_issuer_subtotal(self):
        result = self.results["WMT"]
        self.assertTrue(math.isclose(float(result["ms"]), 56.359721512447194, abs_tol=1e-10))
        self.assertTrue(math.isclose(float(result["mg"]), -0.0033001840843416286, abs_tol=1e-10))


if __name__ == "__main__":
    unittest.main()
