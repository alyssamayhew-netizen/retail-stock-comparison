import csv
import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from research.sec_bulk_dataset_audit import audit_archives, read_archive


class SecBulkDatasetAuditTests(unittest.TestCase):
    def make_archive(self, directory, suffix="2024q2"):
        path = Path(directory) / f"{suffix}.zip"
        sub = (
            "adsh\tcik\tname\tform\tfiled\taccepted\tperiod\n"
            "0000000001-24-000001\t104169\tWalmart Inc.\t10-K\t20240315\t2024-03-15 16:00:00\t20240131\n"
            "0000000001-24-000002\t104169\tWalmart Inc.\t10-Q\t20240515\t2024-05-15 16:00:00\t20240430\n"
        )
        num = (
            "adsh\ttag\tversion\tddate\tqtrs\tuom\tcoreg\tvalue\tsegments\n"
            "0000000001-24-000001\tAssets\tus-gaap/2023\t20240131\t0\tUSD\t\t250000\t\n"
            "0000000001-24-000001\tRevenues\tus-gaap/2023\t20240131\t4\tUSD\t\t600000\t\n"
            "0000000001-24-000001\tAssets\tissuer-extension\t20240131\t0\tUSD\t\t999999\t\n"
            "0000000001-24-000001\tAssets\tus-gaap/2023\t20240131\t0\tEUR\t\t999999\t\n"
            "0000000001-24-000001\tAssets\tus-gaap/2023\t20240131\t0\tUSD\t\t888888\taxis:member\n"
            "0000000001-24-000002\tAssets\tus-gaap/2023\t20240430\t0\tUSD\t\t300000\t\n"
        )
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("SUB.txt", sub)
            archive.writestr("NUM.txt", num)
        return path

    def test_reads_only_standard_usd_consolidated_facts(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_archive(directory)
            mappings, facts = read_archive(path)
        self.assertEqual(mappings["WMT"], {"00000104169"})
        self.assertEqual(len(facts), 2)
        self.assertEqual({row["value"] for row in facts}, {"250000", "600000"})

    def test_annual_fact_coverage_respects_snapshot_and_qtrs(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_archive(directory)
            mappings, coverage = audit_archives(
                [path], snapshots=["2024-07-01"], aliases={"WMT": ["Walmart Inc."]}
            )
        self.assertEqual(mappings[0]["status"], "MATCHED_REVIEW_NAME")
        assets = next(row for row in coverage if row["input_group"] == "total_assets")
        revenue = next(row for row in coverage if row["input_group"] == "revenue")
        self.assertTrue(assets["has_asof_fact"])
        self.assertEqual(assets["selected_value"], "250000")
        self.assertTrue(revenue["has_asof_fact"])
        self.assertEqual(revenue["selected_qtrs"], "4")

    def test_no_future_filing_or_quarterly_duration_is_selected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_archive(directory)
            _, coverage = audit_archives(
                [path], snapshots=["2024-03-01"], aliases={"WMT": ["Walmart Inc."]}
            )
        assets = next(row for row in coverage if row["input_group"] == "total_assets")
        self.assertFalse(assets["has_asof_fact"])


if __name__ == "__main__":
    unittest.main()
