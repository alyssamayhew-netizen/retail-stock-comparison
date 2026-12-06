"""Offline unit tests for SEC diagnostic filtering. Run: python -m unittest discover -s research/tests"""
import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "sec_pit_diagnostic.py"
SPEC = importlib.util.spec_from_file_location("sec_pit_diagnostic", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PointInTimeFilterTests(unittest.TestCase):
    def setUp(self):
        self.facts = {
            "facts": {
                "us-gaap": {
                    "Assets": {
                        "units": {
                            "USD": [
                                {"val": 100, "end": "2022-01-31", "filed": "2022-03-15",
                                 "form": "10-K", "accn": "A1"},
                                {"val": 120, "end": "2023-01-31", "filed": "2023-03-15",
                                 "form": "10-K", "accn": "A2"},
                                {"val": 125, "end": "2023-01-31", "filed": "2023-03-16",
                                 "form": "10-Q", "accn": "A3"},
                                {"val": 130, "end": "2024-01-31", "filed": "2024-03-15",
                                 "form": "10-K", "accn": "A4"},
                            ]
                        }
                    }
                }
            }
        }

    def test_excludes_facts_filed_after_cutoff(self):
        rows = MODULE.collect_candidate_facts(self.facts, MODULE.date.fromisoformat("2023-12-31"))
        self.assertEqual([r["accession"] for r in rows], ["A1", "A2"])

    def test_annual_form_filter_excludes_quarterly_report(self):
        rows = MODULE.collect_candidate_facts(self.facts, MODULE.date.fromisoformat("2024-12-31"))
        self.assertNotIn("A3", [r["accession"] for r in rows])
        self.assertIn("A4", [r["accession"] for r in rows])

    def test_keeps_filing_and_period_dates_separate(self):
        rows = MODULE.collect_candidate_facts(self.facts, MODULE.date.fromisoformat("2023-12-31"))
        row = next(r for r in rows if r["accession"] == "A2")
        self.assertEqual(row["end"], "2023-01-31")
        self.assertEqual(row["filed"], "2023-03-15")


if __name__ == "__main__":
    unittest.main()
