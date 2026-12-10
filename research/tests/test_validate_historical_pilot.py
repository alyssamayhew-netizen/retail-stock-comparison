import csv
import tempfile
import unittest
from pathlib import Path

from research.validate_historical_pilot import validate_pilot


class HistoricalPilotValidationTests(unittest.TestCase):
    def _write(self, path: Path, rows: list[dict], fields: list[str]) -> None:
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_checked_in_pilot_matches_checked_in_live_universe(self):
        root = Path(__file__).resolve().parents[2]
        rows = validate_pilot(
            root / "research" / "HISTORICAL_TRACK_RECORD_PILOT.csv",
            root / "retail_company_scores.csv",
        )
        self.assertEqual(len(rows), 19)
        self.assertEqual(len({row["category_universe"] for row in rows}), 9)

    def test_accepts_matching_us_subset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pilot = root / "pilot.csv"
            universe = root / "universe.csv"
            self._write(pilot, [{
                "ticker": "WMT", "company": "Walmart Inc.", 
                "category_universe": "General Merchandise & Discount",
                "country": "United States", "pilot_role": "sample"
            }], ["ticker", "company", "category_universe", "country", "pilot_role"])
            self._write(universe, [{
                "Ticker": "WMT", "Company": "Walmart Inc.",
                "Category_Universe": "General Merchandise & Discount",
                "Country": "United States"
            }], ["Ticker", "Company", "Category_Universe", "Country"])
            self.assertEqual(len(validate_pilot(pilot, universe)), 1)

    def test_rejects_ticker_not_in_universe(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pilot, universe = root / "pilot.csv", root / "universe.csv"
            self._write(pilot, [{
                "ticker": "FAKE", "company": "Fake Co",
                "category_universe": "Retail", "country": "United States"
            }], ["ticker", "company", "category_universe", "country"])
            self._write(universe, [{"Ticker": "WMT", "Company": "Walmart Inc.", "Category_Universe": "General Merchandise & Discount", "Country": "United States"}], ["Ticker", "Company", "Category_Universe", "Country"])
            with self.assertRaisesRegex(ValueError, "not present"):
                validate_pilot(pilot, universe)

    def test_rejects_duplicate_ticker(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pilot, universe = root / "pilot.csv", root / "universe.csv"
            row = {"ticker": "WMT", "company": "Walmart Inc.",
                   "category_universe": "General Merchandise & Discount",
                   "country": "United States"}
            self._write(pilot, [row, row], list(row))
            self._write(universe, [{
                "Ticker": "WMT", "Company": "Walmart Inc.",
                "Category_Universe": "General Merchandise & Discount",
                "Country": "United States"
            }], ["Ticker", "Company", "Category_Universe", "Country"])
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                validate_pilot(pilot, universe)


if __name__ == "__main__":
    unittest.main()
