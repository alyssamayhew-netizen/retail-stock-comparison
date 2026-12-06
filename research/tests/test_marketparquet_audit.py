import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "marketparquet_audit.py"
SPEC = importlib.util.spec_from_file_location("marketparquet_audit", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class MarketParquetAuditTests(unittest.TestCase):
    def test_current_date_schema_and_delisted_rows(self):
        frame = pd.DataFrame({
            "date": ["2026-12-03", "2026-12-03", "2026-12-03"],
            "symbol": ["AAA", "BBB-DELISTED", "CCC"],
            "close": [10.0, 0.25, 30.0],
            "open": [9.8, 0.2, 29.0],
        })
        report = MODULE.audit_frame(frame)
        self.assertEqual(report["date_min"], "2026-12-03")
        self.assertEqual(report["unique_symbols"], 3)
        self.assertEqual(report["delisted_suffix_rows"], 1)
        self.assertEqual(report["duplicate_symbol_date_rows"], 0)
        self.assertFalse(report["dividend_field_present"])
        self.assertIn("dividend", " ".join(report["warnings"]).lower())

    def test_legacy_timestamp_schema_and_duplicates(self):
        frame = pd.DataFrame({
            "timestamp": ["2025-01-02", "2025-01-02"],
            "symbol": ["AAA", "AAA"],
            "close": [10.0, 10.1],
            "dividend": [0.0, 0.0],
            "split": [1.0, 1.0],
        })
        report = MODULE.audit_frame(frame)
        self.assertEqual(report["date_column"], "timestamp")
        self.assertEqual(report["duplicate_symbol_date_rows"], 2)
        self.assertTrue(report["dividend_field_present"])
        self.assertTrue(report["split_field_present"])
        self.assertTrue(any("Duplicate" in w for w in report["warnings"]))


if __name__ == "__main__":
    unittest.main()
