import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "marketparquet_adapter.py"
SPEC = importlib.util.spec_from_file_location("marketparquet_adapter", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class MarketParquetAdapterTests(unittest.TestCase):
    def test_normalizes_current_and_legacy_daily_schemas(self):
        current = pd.DataFrame({
            "date": ["2026-12-03", "2026-12-03"],
            "symbol": ["AAA", "BAD-DELISTED"],
            "asset_type": ["Stock", "Stock"],
            "close": [10.0, 0.5],
        })
        legacy = pd.DataFrame({
            "timestamp": ["2026-12-04 00:00:00"],
            "symbol": ["BBB"],
            "asset_type": ["Stock"],
            "close": [20.0],
        })
        out = MODULE.normalize_daily_prices([current, legacy])
        self.assertEqual(list(out.columns), ["date", "ticker", "split_adjusted_close"])
        self.assertEqual(out["ticker"].tolist(), ["AAA", "BAD-DELISTED", "BBB"])
        self.assertEqual(out["date"].dt.strftime("%Y-%m-%d").tolist(),
                         ["2026-12-03", "2026-12-03", "2026-12-04"])

    def test_excludes_etfs_and_keeps_delisted_suffix(self):
        frame = pd.DataFrame({
            "date": ["2026-12-03", "2026-12-03"],
            "symbol": ["SPY", "XYZ-DELISTED"],
            "asset_type": ["ETF", "Stock"],
            "close": [600.0, 0.2],
        })
        out = MODULE.normalize_daily_prices([frame])
        self.assertEqual(out["ticker"].tolist(), ["XYZ-DELISTED"])

    def test_rejects_duplicates_and_bad_prices(self):
        duplicate = pd.DataFrame({
            "date": ["2026-12-03", "2026-12-03"],
            "symbol": ["AAA", "AAA"],
            "close": [10.0, 10.1],
        })
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            MODULE.normalize_daily_prices([duplicate])
        bad = duplicate.iloc[:1].copy()
        bad.loc[0, "close"] = 0
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            MODULE.normalize_daily_prices([bad])


if __name__ == "__main__":
    unittest.main()
