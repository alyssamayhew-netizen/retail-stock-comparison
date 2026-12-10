import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "security_master.py"
SPEC = importlib.util.spec_from_file_location("security_master", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def rows():
    return pd.DataFrame([
        {"ticker": "OLD", "cik": "123", "valid_from": "2000-01-01",
         "valid_to": "2010-06-30", "source": "filing", "source_reference": "evidence-1"},
        {"ticker": "OLD", "cik": "456", "valid_from": "2010-07-01",
         "valid_to": None, "source": "filing", "source_reference": "evidence-2"},
        {"ticker": "NEW-DELISTED", "cik": "123", "valid_from": "2005-01-01",
         "valid_to": "2008-12-31", "source": "exchange", "source_reference": "evidence-3"},
    ])


class SecurityMasterTests(unittest.TestCase):
    def test_resolves_historical_ticker_reuse_by_as_of_date(self):
        mapping = MODULE.prepare_identity_map(rows())
        old = MODULE.resolve_ticker(mapping, "old", "2010-06-30")
        new = MODULE.resolve_ticker(mapping, "OLD", "2010-07-01")
        self.assertEqual(old["cik"], "0000000123")
        self.assertEqual(new["cik"], "0000000456")

    def test_preserves_delisted_suffix_and_returns_none_outside_window(self):
        mapping = MODULE.prepare_identity_map(rows())
        result = MODULE.resolve_ticker(mapping, "new-delisted", "2007-01-01")
        self.assertEqual(result["ticker"], "NEW-DELISTED")
        self.assertEqual(result["cik"], "0000000123")
        self.assertIsNone(MODULE.resolve_ticker(mapping, "NEW-DELISTED", "2009-01-01"))

    def test_rejects_overlapping_ticker_assignments(self):
        frame = rows()
        frame.loc[1, "valid_from"] = "2010-06-30"
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            MODULE.prepare_identity_map(frame)

    def test_requires_evidence_and_valid_cik(self):
        frame = rows()
        frame.loc[0, "source_reference"] = ""
        with self.assertRaisesRegex(ValueError, "source_reference"):
            MODULE.prepare_identity_map(frame)
        frame = rows()
        frame.loc[0, "cik"] = "12A"
        with self.assertRaisesRegex(ValueError, "CIKs"):
            MODULE.prepare_identity_map(frame)


if __name__ == "__main__":
    unittest.main()
