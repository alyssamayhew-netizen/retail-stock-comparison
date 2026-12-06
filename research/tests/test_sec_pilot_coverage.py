import unittest
from research.sec_pilot_coverage import audit_company, parse_sec_ticker_map


class SecPilotCoverageTests(unittest.TestCase):
    def test_parse_current_sec_ticker_map(self):
        payload = {
            "fields": ["cik", "name", "ticker", "exchange"],
            "data": [[104169, "Walmart Inc.", "WMT", "Nasdaq"]],
        }
        parsed = parse_sec_ticker_map(payload)
        self.assertEqual(parsed["WMT"]["cik"], "0000104169")
        self.assertEqual(parsed["WMT"]["sec_name"], "Walmart Inc.")

    def test_rejects_unexpected_ticker_map_schema(self):
        with self.assertRaises(ValueError):
            parse_sec_ticker_map({"fields": ["symbol"], "data": []})

    def test_rejects_duplicate_tickers_in_sec_map(self):
        payload = {
            "fields": ["cik", "name", "ticker", "exchange"],
            "data": [
                [104169, "Walmart Inc.", "WMT", "Nasdaq"],
                [999999, "Another issuer", "WMT", "NYSE"],
            ],
        }
        with self.assertRaisesRegex(ValueError, "duplicate ticker"):
            parse_sec_ticker_map(payload)

    def test_audit_reports_snapshot_rows_and_asof_fact(self):
        mapping = {"cik": "0000000001", "sec_name": "Example Co", "exchange": "NYSE"}
        facts = {
            "facts": {
                "us-gaap": {
                    "Assets": {
                        "units": {
                            "USD": [
                                {
                                    "end": "2021-01-31",
                                    "filed": "2021-03-15",
                                    "form": "10-K",
                                    "val": 100,
                                    "accn": "a",
                                }
                            ],
                            "EUR": [
                                {
                                    "end": "2021-01-31",
                                    "filed": "2021-03-15",
                                    "form": "10-K",
                                    "val": 999,
                                    "accn": "eur",
                                }
                            ],
                        }
                    }
                },
                "issuer-extension": {
                    "Assets": {
                        "units": {
                            "USD": [
                                {
                                    "end": "2021-01-31",
                                    "filed": "2021-03-15",
                                    "form": "10-K",
                                    "val": 777,
                                    "accn": "custom",
                                }
                            ]
                        }
                    }
                }
            }
        }
        rows = audit_company("EXM", mapping, facts)
        assets = [r for r in rows if r["input_group"] == "total_assets"]
        self.assertEqual(len(assets), 8)
        self.assertTrue(assets[3]["has_asof_fact"])
        self.assertEqual(assets[3]["selected_tag"], "Assets")
        self.assertEqual(assets[3]["selected_value"], 100)
        self.assertEqual(assets[3]["selected_unit"], "USD")
        self.assertEqual(assets[3]["selected_taxonomy"], "us-gaap")
        self.assertFalse(assets[0]["has_asof_fact"])


if __name__ == "__main__":
    unittest.main()
