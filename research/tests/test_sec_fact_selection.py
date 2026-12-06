import unittest
from research.sec_fact_selection import latest_asof_fact, select_asof_facts


def fact(end, filed, value, *, start=None, form="10-K", unit="USD", accn="x"):
    row = {"end": end, "filed": filed, "val": value, "form": form,
           "unit": unit, "accn": accn}
    if start:
        row["start"] = start
    return row


class SecFactSelectionTests(unittest.TestCase):
    def test_excludes_facts_filed_after_snapshot(self):
        rows = [
            fact("2021-01-31", "2021-03-15", 100, start="2020-02-01"),
            fact("2022-01-31", "2022-03-15", 200, start="2021-02-01"),
        ]
        selected = latest_asof_fact(rows, "2021-07-01", duration=True)
        self.assertEqual(selected["val"], 100)

    def test_excludes_quarterly_and_ytd_duration_facts(self):
        rows = [
            fact("2021-04-30", "2021-06-01", 20, start="2021-02-01", form="10-Q"),
            fact("2021-07-31", "2021-09-01", 60, start="2021-02-01"),
        ]
        self.assertIsNone(latest_asof_fact(rows, "2021-12-01", duration=True))

    def test_selects_latest_filed_amendment_available_by_cutoff(self):
        rows = [
            fact("2021-01-31", "2021-03-15", 100, start="2020-02-01", accn="original"),
            fact("2021-01-31", "2021-04-10", 105, start="2020-02-01", accn="amended"),
            fact("2021-01-31", "2022-04-10", 110, start="2020-02-01", accn="future"),
        ]
        selected = latest_asof_fact(rows, "2021-07-01", duration=True)
        self.assertEqual(selected["val"], 105)
        self.assertEqual(selected["accn"], "amended")

    def test_instant_fact_requires_no_start_and_uses_latest_end(self):
        rows = [
            fact("2020-01-31", "2020-03-15", 50),
            fact("2021-01-31", "2021-03-15", 60),
            fact("2022-01-31", "2022-03-15", 70, start="2021-02-01"),
        ]
        selected = latest_asof_fact(rows, "2021-07-01", duration=False)
        self.assertEqual(selected["val"], 60)

    def test_rejects_invalid_cutoff(self):
        with self.assertRaises(ValueError):
            select_asof_facts([], "not-a-date", duration=True)


if __name__ == "__main__":
    unittest.main()
