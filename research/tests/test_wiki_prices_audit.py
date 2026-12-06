import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "wiki_prices_audit.py"
SPEC = importlib.util.spec_from_file_location("wiki_prices_audit", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class WikiPricesAuditTests(unittest.TestCase):
    def test_detects_price_and_corporate_action_fields(self):
        frame = pd.DataFrame({
            "ticker": ["AAA", "AAA", "BBB"],
            "date": ["2017-01-03", "2017-01-04", "2017-01-03"],
            "adj_close": [10.0, 10.5, 20.0],
            "ex-dividend": [0.0, 0.1, 0.0],
            "split_ratio": [1.0, 1.0, 1.0],
        })
        report = MODULE.audit_frame(frame)
        self.assertEqual(report["rows"], 3)
        self.assertEqual(report["unique_symbols"], 2)
        self.assertEqual(report["date_min"], "2017-01-03")
        self.assertEqual(report["date_max"], "2017-01-04")
        self.assertTrue(report["corporate_action_fields_present"])
        self.assertEqual(report["duplicate_symbol_date_rows"], 0)

    def test_flags_missing_corporate_action_fields(self):
        frame = pd.DataFrame({
            "symbol": ["AAA"],
            "timestamp": ["2017-01-03"],
            "close": [10.0],
        })
        report = MODULE.audit_frame(frame)
        self.assertFalse(report["corporate_action_fields_present"])
        self.assertTrue(any("dividend" in warning for warning in report["warnings"]))
        self.assertTrue(any("split" in warning for warning in report["warnings"]))
        self.assertTrue(any("plain close" in warning for warning in report["warnings"]))


if __name__ == "__main__":
    unittest.main()
