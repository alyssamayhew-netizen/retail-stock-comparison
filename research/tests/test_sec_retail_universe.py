import importlib.util
import pathlib
import unittest

import pandas as pd

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "sec_retail_universe.py"
SPEC = importlib.util.spec_from_file_location("sec_retail_universe", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class RetailUniverseTests(unittest.TestCase):
    def test_keeps_documented_annual_variants_and_excludes_restaurants_and_quarters(self):
        frame = pd.DataFrame({
            "g_conformed_submission_type": [
                "10-K", "10-K/A", "10KSB", "10-K405", "10-KT",
                "10-Q", "10-Q/A", "10KSB40", "10KT405/A",
                "10-K"
            ],
            "g_filed_as_of_date": [
                "20240301", "20240302", "20010301", "20020301", "20030301",
                "20240501", "20240502", "20040301", "20050301", "20240303"
            ],
            "g_accession_number": [f"0000000001-24-{i:06d}" for i in range(1, 11)],
            "cd_central_index_key": ["1"] * 9 + ["2"],
            "cd_standard_industrial_classification": [
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-DEPARTMENT STORES [5311]",
                "RETAIL-EATING PLACES [5812]"
            ],
            "cd_company_conformed_name": ["SHOP A"] * 9 + ["RESTAURANT B"],
        })
        result = MODULE.filter_retail_annual_headers(frame)
        self.assertEqual(len(result), 7)
        self.assertEqual(set(result["sic_code"]), {5311})
        self.assertEqual(set(result["issuer_cik"]), {"0000000001"})
        self.assertNotIn("10-Q", set(result["g_conformed_submission_type"]))

    def test_annual_form_recognizes_variants_and_rejects_quarterly_forms(self):
        for form in ("10-K", "10-K/A", "10-K405", "10KSB", "10-KSB", "10KSB40", "10-KT", "10KT405/A"):
            self.assertTrue(MODULE.is_annual_form(form), form)
        for form in ("10-Q", "10-Q/A", "8-K", ""):
            self.assertFalse(MODULE.is_annual_form(form), form)

    def test_parses_sic_and_excludes_non_retail(self):
        self.assertEqual(MODULE.parse_sic("RETAIL-GROCERY STORES [5411]"), 5411)
        self.assertIsNone(MODULE.parse_sic("unknown"))
        self.assertTrue(MODULE.is_retail_sic(5411))
        self.assertFalse(MODULE.is_retail_sic(5812))
        self.assertFalse(MODULE.is_retail_sic(7372))


if __name__ == "__main__":
    unittest.main()
