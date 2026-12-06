import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "marketparquet_coverage.py"
SPEC = importlib.util.spec_from_file_location("marketparquet_coverage", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class MarketParquetCoverageTests(unittest.TestCase):
    def setUp(self):
        self.sessions = pd.to_datetime([
            "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"
        ])
        self.windows = {
            "AAA": ("2026-12-01", "2026-12-04"),
            "BBB-DELISTED": ("2026-12-02", "2026-12-03"),
        }

    def test_reports_missing_sessions_with_dated_windows(self):
        prices = pd.DataFrame({
            "date": pd.to_datetime(["2026-12-01", "2026-12-03", "2026-12-02"]),
            "ticker": ["AAA", "AAA", "BBB-DELISTED"],
            "split_adjusted_close": [10.0, 11.0, 5.0],
        })
        report = MODULE.audit_price_coverage(prices, self.sessions, self.windows)
        self.assertEqual(report["expected_ticker_sessions"], 6)
        self.assertEqual(report["observed_ticker_sessions"], 3)
        self.assertEqual(report["missing_ticker_sessions"], 3)
        self.assertEqual(report["per_ticker"][0]["missing_session_dates"],
                         ["2026-12-02", "2026-12-04"])

    def test_flags_unexpected_ticker_and_out_of_window_row(self):
        prices = pd.DataFrame({
            "date": pd.to_datetime(["2026-12-04", "2026-12-01"]),
            "ticker": ["AAA", "EXTRA"],
            "split_adjusted_close": [10.0, 2.0],
        })
        report = MODULE.audit_price_coverage(prices, self.sessions, self.windows)
        self.assertEqual(report["unexpected_tickers"], ["EXTRA"])
        self.assertEqual(report["per_ticker"][0]["out_of_window_rows"], 0)

    def test_rejects_duplicate_rows_and_bad_prices(self):
        duplicate = pd.DataFrame({
            "date": pd.to_datetime(["2026-12-01", "2026-12-01"]),
            "ticker": ["AAA", "AAA"],
            "split_adjusted_close": [10.0, 10.1],
        })
        with self.assertRaisesRegex(ValueError, "duplicate"):
            MODULE.audit_price_coverage(duplicate, self.sessions, self.windows)
        bad = duplicate.iloc[:1].copy()
        bad.loc[0, "split_adjusted_close"] = 0
        with self.assertRaisesRegex(ValueError, "nonpositive"):
            MODULE.audit_price_coverage(bad, self.sessions, self.windows)


if __name__ == "__main__":
    unittest.main()
