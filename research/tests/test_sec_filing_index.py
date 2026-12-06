import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "sec_filing_index.py"
SPEC = importlib.util.spec_from_file_location("sec_filing_index", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class MasterIndexTests(unittest.TestCase):
    def test_extracts_annual_filings_and_zero_pads_cik(self):
        sample = """Description: Master Index of EDGAR Dissemination Feed
CIK|Company Name|Form Type|Date Filed|Filename
--------------------------------------------------------------------------------
104169|WALMART INC|10-K|2024-03-15|edgar/data/104169/000010416924000012.txt
27419|TARGET CORP|10-Q|2024-05-20|edgar/data/27419/000002741924000099.txt
909832|COSTCO WHOLESALE CORP|10-K|2024-10-10|edgar/data/909832/000090983224000088.txt
"""
        rows = MODULE.parse_master_index(sample)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["cik"], "00000104169")
        self.assertEqual(rows[0]["form"], "10-K")
        self.assertEqual(rows[1]["company"], "COSTCO WHOLESALE CORP")

    def test_skips_malformed_lines_and_non_annual_forms(self):
        sample = """CIK|Company Name|Form Type|Date Filed|Filename
not-a-cik|BROKEN|10-K|2024-01-01|bad.txt
123|COMPANY|8-K|2024-01-02|eightk.txt
123|COMPANY|10-K|2024-01-03|annual.txt|extra
"""
        self.assertEqual(MODULE.parse_master_index(sample), [])


if __name__ == "__main__":
    unittest.main()
