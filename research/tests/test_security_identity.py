import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "security_identity.py"
SPEC = importlib.util.spec_from_file_location("security_identity", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SecurityIdentityTests(unittest.TestCase):
    def records(self):
        return pd.DataFrame([
            {"ticker": "OLD", "cik": "1234", "valid_from": "2010-01-01",
             "valid_to": "2015-06-30", "evidence_source": "SEC filing"},
            {"ticker": "NEW", "cik": "1234", "valid_from": "2015-07-01",
             "valid_to": "2020-12-31", "evidence_source": "SEC filing"},
            {"ticker": "OLD", "cik": "987654", "valid_from": "2016-01-01",
             "valid_to": "2020-12-31", "evidence_source": "Exchange notice"},
        ])

    def test_normalizes_cik_and_resolves_date_specific_identity(self):
        out = MODULE.normalize_identity_intervals(self.records())
        self.assertEqual(out.iloc[0]["cik"], "0000001234")
        self.assertEqual(MODULE.resolve_ticker_at_date(out, "old", "2012-05-01"),
                         "0000001234")
        self.assertEqual(MODULE.resolve_ticker_at_date(out, "OLD", "2018-01-01"),
                         "0000987654")
        self.assertIsNone(MODULE.resolve_ticker_at_date(out, "OLD", "2022-01-01"))

    def test_allows_same_ticker_reuse_after_prior_interval(self):
        out = MODULE.normalize_identity_intervals(self.records())
        self.assertEqual(len(out), 3)

    def test_rejects_overlapping_different_cik_assignments(self):
        records = self.records()
        records.loc[len(records)] = {
            "ticker": "OLD", "cik": "5555", "valid_from": "2014-01-01",
            "valid_to": "2017-01-01", "evidence_source": "Unverified"
        }
        with self.assertRaisesRegex(ValueError, "overlapping assignments"):
            MODULE.normalize_identity_intervals(records)

    def test_rejects_missing_evidence(self):
        records = self.records()
        records.loc[0, "evidence_source"] = ""
        with self.assertRaisesRegex(ValueError, "evidence source"):
            MODULE.normalize_identity_intervals(records)

    def test_rejects_invalid_dates_and_reversed_intervals(self):
        records = self.records()
        records.loc[0, "valid_from"] = "not-a-date"
        with self.assertRaisesRegex(ValueError, "valid start"):
            MODULE.normalize_identity_intervals(records)
        records = self.records()
        records.loc[0, "valid_from"] = "2016-01-01"
        with self.assertRaisesRegex(ValueError, "must not follow"):
            MODULE.normalize_identity_intervals(records)


if __name__ == "__main__":
    unittest.main()
