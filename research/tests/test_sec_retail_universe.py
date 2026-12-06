import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "sec_retail_universe.py"
SPEC = importlib.util.spec_from_file_location("sec_retail_universe", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class RetailUniverseTests(unittest.TestCase):
    def test_keeps_retail_10k_filings_and_excludes_restaurants(self):
        frame = pd.DataFrame({
            "g_conformed_submission_type": ["10-K", "10-K/A", "10-Q", "10-K"],
            "g_filed_as_of_date": ["20240301", "20240302", "20240501", "20240303"],
            "g_accession_number": [
                "0000000001-24-000001", "0000000001-24-000002",
                "0000000001-24-000003", "0000000001-24-000004"
            ],
            "cd_central_index_key": ["1", "1", "1", "2"],
            "cd_standard_industrial_classification": [
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-EATING PLACES [5812]"
            ],
            "cd_company_conformed_name": ["SHOP A", "SHOP A", "SHOP A", "RESTAURANT B"],
        })
        result = MODULE.filter_retail_annual_headers(frame)
        self.assertEqual(len(result), 2)
        self.assertEqual(set(result["sic_code"]), {5311})
        self.assertEqual(set(result["issuer_cik"]), {"0000000001"})

    def test_parses_sic_and_excludes_non_retail(self):
        self.assertEqual(MODULE.parse_sic("RETAIL-GROCERY STORES [5411]"), 5411)
        self.assertIsNone(MODULE.parse_sic("unknown"))
        self.assertTrue(MODULE.is_retail_sic(5411))
        self.assertFalse(MODULE.is_retail_sic(5812))
        self.assertFalse(MODULE.is_retail_sic(7372))


if __name__ == "__main__":
    unittest.main()
