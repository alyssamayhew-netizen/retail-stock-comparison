import csv, math, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
 with (ROOT/name).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
class PreferredAndLeaseVerificationTests(unittest.TestCase):
 def test_register_covers_all_24_company_snapshot_filings(self):
  rows=read("PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv")
  self.assertEqual(len(rows),24)
  self.assertEqual(len({(r["snapshot_date"],r["ticker"]) for r in rows}),24)
  self.assertTrue(all(r["source_10k_url"].startswith("https://www.sec.gov/Archives/edgar/") for r in rows))
 def test_finance_lease_amounts_are_verified_and_reconcile(self):
  verified=read("PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv")
  normalized={(r["snapshot_date"],r["ticker"]):r for r in read("HARMONIZED_POINT_IN_TIME_INPUTS.csv")}
  for v in verified:
   key=(v["snapshot_date"],v["ticker"]);r=normalized[key]
   current=float(v["finance_lease_current_usd_millions"]);noncurrent=float(v["finance_lease_noncurrent_usd_millions"]);total=float(v["finance_lease_total_usd_millions"])
   self.assertGreater(current,0);self.assertGreater(noncurrent,0)
   self.assertTrue(math.isclose(current+noncurrent,total,abs_tol=0.001))
   self.assertEqual(r["finance_lease_capture_status"],"verified from original 10-K balance-sheet lease note")
   self.assertTrue(math.isclose(float(r["finance_lease_current_usd_millions"]),current,abs_tol=1e-9))
   self.assertTrue(math.isclose(float(r["finance_lease_long_usd_millions"]),noncurrent,abs_tol=1e-9))
   self.assertTrue(math.isclose(float(r["finance_lease_total_usd_millions"]),total,abs_tol=0.001))
 def test_preferred_stock_zeros_have_explicit_evidence_status(self):
  verified=read("PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv")
  normalized={(r["snapshot_date"],r["ticker"]):r for r in read("HARMONIZED_POINT_IN_TIME_INPUTS.csv")}
  for v in verified:
   key=(v["snapshot_date"],v["ticker"]);r=normalized[key]
   self.assertEqual(float(v["preferred_stock_usd_millions"]),0.0)
   self.assertIn(v["preferred_stock_verification_status"],("explicit_no_shares","no_separate_balance_or_class"))
   self.assertTrue(v["preferred_stock_evidence"])
   self.assertEqual(float(r["preferred_stock_usd_millions"]),0.0)
   self.assertIn(v["preferred_stock_evidence"],r["preferred_stock_status"])
 def test_expected_edge_cases_are_not_silently_zeroed(self):
  by={(r["snapshot_date"],r["ticker"]):r for r in read("PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv")}
  self.assertEqual((float(by[("2022-07-01","WMT")]["finance_lease_current_usd_millions"]),float(by[("2022-07-01","WMT")]["finance_lease_noncurrent_usd_millions"])),(511.0,4243.0))
  self.assertEqual((float(by[("2022-07-01","HD")]["finance_lease_current_usd_millions"]),float(by[("2022-07-01","HD")]["finance_lease_noncurrent_usd_millions"])),(198.0,3038.0))
  self.assertEqual((float(by[("2025-07-01","AZO")]["finance_lease_current_usd_millions"]),float(by[("2025-07-01","AZO")]["finance_lease_noncurrent_usd_millions"])),(115.559,283.882))
if __name__=="__main__":unittest.main()
