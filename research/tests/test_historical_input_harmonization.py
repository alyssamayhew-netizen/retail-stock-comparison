import csv, math, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from harmonize_historical_inputs import calculate_from_sources
class HistoricalHarmonizationTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.inputs,cls.results,cls.strategies=calculate_from_sources(ROOT)
  cls.im={(r["snapshot_date"],r["ticker"]):r for r in cls.inputs}
 def test_four_snapshots_have_complete_coverage(self):
  self.assertEqual((len(self.inputs),len(self.results),len(self.strategies)),(24,24,16))
  self.assertEqual({r["ticker"] for r in self.inputs},{"WMT","TGT","HD","LOW","COST","AZO"})
 def test_ordinary_debt_excludes_leases_and_reconciles_snoa(self):
  for r in self.inputs:
   self.assertTrue(math.isclose(r["ordinary_debt_usd_millions"],r["short_term_debt_usd_millions"]+r["current_maturities_usd_millions"]+r["long_term_debt_usd_millions"],abs_tol=1e-9))
   expected=(r["ordinary_debt_usd_millions"]+r["noncontrolling_interest_usd_millions"]+r["preferred_stock_usd_millions"]+r["common_equity_usd_millions"]-r["cash_usd_millions"])/r["total_assets_usd_millions"]
   self.assertTrue(math.isclose(r["snoa_debt_only"],expected,abs_tol=1e-12))
 def test_operating_income_candidate_used_for_all_ebit_factors(self):
  for r in self.inputs:
   self.assertGreater(r["operating_income_ebit_usd_millions"],0)
   self.assertIn("operating",r["ebit_source_note"].lower())
  self.assertEqual(self.im[("2025-07-01","TGT")]["operating_income_ebit_usd_millions"],5566.0)
  self.assertEqual(self.im[("2025-07-01","HD")]["operating_income_ebit_usd_millions"],21526.0)
  self.assertEqual(self.im[("2025-07-01","COST")]["operating_income_ebit_usd_millions"],9285.0)
 def test_2022_lease_inclusive_inputs_are_corrected(self):
  self.assertEqual(self.im[("2022-07-01","WMT")]["ordinary_debt_usd_millions"],38077.0)
  self.assertEqual(self.im[("2022-07-01","COST")]["ordinary_debt_usd_millions"],7532.0)
  self.assertTrue(math.isclose(self.im[("2022-07-01","WMT")]["snoa_debt_only"],0.47050559503389694,abs_tol=1e-10))
 def test_2025_strategy_uses_consistent_ebit(self):
  r=next(x for x in self.strategies if x["snapshot_date"]=="2025-07-01" and x["strategy"]=="Overall")
  self.assertEqual(r["selected_tickers"],"COST;TGT;WMT")
  self.assertTrue(math.isclose(r["portfolio_return_pct"],12.319333333333335,abs_tol=1e-9))
 def test_committed_outputs_match_calculation(self):
  for filename,expected in (("HARMONIZED_POINT_IN_TIME_INPUTS.csv",self.inputs),("HARMONIZED_FACTOR_RESULTS.csv",self.results),("HARMONIZED_STRATEGY_COMPARISON.csv",self.strategies)):
   with (ROOT/filename).open(newline="",encoding="utf-8") as f:actual=list(csv.DictReader(f))
   self.assertEqual(len(actual),len(expected))
   for a,e in zip(actual,expected):
    for k,v in e.items():
     if k in a and isinstance(v,float):self.assertTrue(math.isclose(float(a[k]),v,rel_tol=1e-9,abs_tol=1e-9),(filename,k,a[k],v))
if __name__=="__main__":unittest.main()
