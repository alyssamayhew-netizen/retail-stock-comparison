import csv
import math
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "SEC_PILOT_2025_VERIFIED_INPUTS.csv"


class VerifiedPilotInputTests(unittest.TestCase):
    def test_all_six_rows_recalculate(self):
        with DATA.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual({r["ticker"] for r in rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        self.assertEqual(len(rows), 6)
        for row in rows:
            ca = float(row["current_assets_usd_millions"])
            cl = float(row["current_liabilities_usd_millions"])
            ta = float(row["total_assets_usd_millions"])
            ni = float(row["net_income_usd_millions"])
            ocf = float(row["operating_cash_flow_usd_millions"])
            self.assertGreater(ta, 0)
            self.assertTrue(math.isclose(float(row["nwc_usd_millions"]), ca-cl, rel_tol=0, abs_tol=1e-9))
            self.assertTrue(math.isclose(float(row["nwc_to_assets"]), (ca-cl)/ta, rel_tol=0, abs_tol=1e-12))
            self.assertTrue(math.isclose(float(row["sta"]), (ni-ocf)/ta, rel_tol=0, abs_tol=1e-12))
            self.assertEqual(row["verification_status"], "manually_verified_against_sec_10k_html")


if __name__ == "__main__":
    unittest.main()
