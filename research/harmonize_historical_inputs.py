"""Rebuild all four historical snapshots with one debt and EBIT convention."""
import csv
from pathlib import Path
TICKERS=("WMT","TGT","HD","LOW","COST","AZO")
DATES=("2022-07-01","2023-07-01","2024-07-01","2025-07-01")
SNAPSHOT_FILES={"2022-07-01":("PILOT_2022_WMT_SNAPSHOT_INPUTS.csv","PILOT_2022_TGT_HD_SNAPSHOT_INPUTS.csv","PILOT_2022_LOW_SNAPSHOT_INPUTS.csv","PILOT_2022_COST_SNAPSHOT_INPUTS.csv","PILOT_2022_AZO_SNAPSHOT_INPUTS.csv"),"2023-07-01":("PILOT_2023_SNAPSHOT_INPUTS.csv",),"2024-07-01":("PILOT_2024_SNAPSHOT_INPUTS.csv",)}
RESULT_FILES={"2022-07-01":"PILOT_2022_FULL_FACTOR_RESULTS.csv","2023-07-01":"PILOT_2023_FULL_FACTOR_RESULTS.csv","2024-07-01":"PILOT_2024_FULL_FACTOR_RESULTS.csv","2025-07-01":"PILOT_2025_FULL_FACTOR_RESULTS.csv"}
def read(path):
 with path.open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
def n(r,k):
 v=r.get(k,"");return 0.0 if v in ("",None) else float(v)
def idx(path):return {r["ticker"]:r for r in read(path)}
def percentile(rows,key,lower=False):
 a=sorted(rows,key=lambda r:r[key],reverse=not lower);out={};i=0
 while i<len(a):
  j=i+1
  while j<len(a) and a[j][key]==a[i][key]:j+=1
  p=((i+1+j)/2)/len(a)*100
  for r in a[i:j]:out[r["ticker"]]=p
  i=j
 return out
def calculate_from_sources(root):
 snaps={}
 for date,files in SNAPSHOT_FILES.items():
  for file in files:
   for r in read(root/file):snaps[(date,r["ticker"])]=r
 old={}
 for date,file in RESULT_FILES.items():
  for r in read(root/file):old[(date,r["ticker"])]=r
 s25=idx(root/"PILOT_2025_SNOA_INPUTS.csv");e25=idx(root/"PILOT_2025_EY_ROC_PROXY_INPUTS.csv");z25=idx(root/"PILOT_2025_ALTMAN_Z_INPUTS.csv");b25=idx(root/"PILOT_2025_EBIT_MAPPING_SENSITIVITY_INPUTS.csv")
 verified={(r["snapshot_date"],r["ticker"]):r for r in read(root/"PREFERRED_STOCK_LEASE_VERIFICATION_REGISTER.csv")}
 inputs=[];results=[]
 for date in DATES:
  for ticker in TICKERS:
   prior=old[(date,ticker)];v=verified[(date,ticker)]
   if date=="2025-07-01":
    s,e,z,b=s25[ticker],e25[ticker],z25[ticker],b25[ticker]
    short=n(e,"short_term_debt_usd_millions");current=n(e,"current_maturities_usd_millions");long=n(e,"long_term_debt_usd_millions")
    lease_c=float(v["finance_lease_current_usd_millions"]);lease_l=float(v["finance_lease_noncurrent_usd_millions"]);lease_status="verified from original 10-K balance-sheet lease note"
    ta=n(s,"total_assets_usd_millions");cash=n(s,"cash_and_equivalents_usd_millions");nci=n(s,"noncontrolling_interest_usd_millions");pref=float(v["preferred_stock_usd_millions"]);equity=n(s,"common_stock_equity_usd_millions")
    ca=n(s,"current_assets_usd_millions");cl=n(s,"current_liabilities_usd_millions");ppe=n(s,"net_ppe_usd_millions")
    retained=n(z,"retained_earnings_usd_millions");mcap=n(z,"market_cap_usd_millions");liab=n(z,"total_liabilities_usd_millions");sales=n(z,"sales_usd_millions")
    ebit=n(b,"operating_income_candidate_usd_millions");ebit_note=b["source_note"];filing=s["annual_filing_date"];pref_status=v["preferred_stock_verification_status"]+"; "+v["preferred_stock_evidence"];source="2025 factor-specific SEC reconstructions"
   else:
    s=snaps[(date,ticker)];short=n(s,"short_term_borrowings_usd_millions");current=n(s,"current_maturities_long_term_debt_usd_millions");long=n(s,"long_term_debt_usd_millions")
    lease_c=float(v["finance_lease_current_usd_millions"]);lease_l=float(v["finance_lease_noncurrent_usd_millions"])
    lease_status="verified from original 10-K balance-sheet lease note"
    ta=n(s,"total_assets_usd_millions");cash=n(s,"cash_usd_millions");nci=n(s,"noncontrolling_interest_usd_millions");pref=float(v["preferred_stock_usd_millions"]);equity=n(s,"common_stock_equity_usd_millions")
    ca=n(s,"current_assets_usd_millions");cl=n(s,"current_liabilities_usd_millions");ppe=n(s,"net_ppe_usd_millions")
    retained=n(s,"retained_earnings_usd_millions");mcap=n(s,"market_cap_usd_millions");liab=n(s,"total_liabilities_usd_millions");sales=n(s,"total_revenue_usd_millions")
    ebit=n(s,"operating_income_candidate_usd_millions");ebit_note="Filed operating income; AutoZone reported operating profit";filing=s["annual_filing_date"]
    pref_status=v["preferred_stock_verification_status"]+"; "+v["preferred_stock_evidence"];source="Existing SEC snapshot input"
   debt=short+current+long;nwc=ca-cl;ev=mcap+debt-(cash+ca-cl)+pref+nci
   snoa=((ta-cash)-(ta-debt-nci-pref-equity))/ta;ey=ebit/ev;roc=ebit/(ppe+nwc)
   z=.012*nwc/ta+.014*retained/ta+.033*ebit/ta+.006*mcap/liab+.999*sales/ta
   inputs.append({"snapshot_date":date,"ticker":ticker,"annual_filing_date":filing,"total_assets_usd_millions":ta,"cash_usd_millions":cash,"short_term_debt_usd_millions":short,"current_maturities_usd_millions":current,"long_term_debt_usd_millions":long,"finance_lease_current_usd_millions":lease_c,"finance_lease_long_usd_millions":lease_l,"finance_lease_total_usd_millions":lease_c+lease_l,"finance_lease_capture_status":lease_status,"finance_lease_verification_source":v["finance_lease_evidence"],"preferred_stock_evidence":v["preferred_stock_evidence"],"ordinary_debt_usd_millions":debt,"common_equity_usd_millions":equity,"noncontrolling_interest_usd_millions":nci,"preferred_stock_usd_millions":pref,"preferred_stock_status":pref_status,"current_assets_usd_millions":ca,"current_liabilities_usd_millions":cl,"working_capital_usd_millions":nwc,"net_ppe_usd_millions":ppe,"retained_earnings_usd_millions":retained,"market_cap_usd_millions":mcap,"total_liabilities_usd_millions":liab,"sales_usd_millions":sales,"operating_income_ebit_usd_millions":ebit,"ebit_source_note":ebit_note,"source_note":source,"enterprise_value_debt_only_usd_millions":ev,"snoa_debt_only":snoa,"earnings_yield_operating_income":ey,"roc_operating_income":roc,"altman_z_operating_income":z})
   results.append({"snapshot_date":date,"ticker":ticker,"nwc_to_assets":n(prior,"nwc_to_assets" if "nwc_to_assets" in prior else "nwc_ta"),"sta":n(prior,"sta"),"snoa_debt_only":snoa,"cfoa":n(prior,"cfoa"),"altman_z_operating_income":z,"bm":n(prior,"bm"),"earnings_yield_operating_income":ey,"roc_operating_income":roc,"ms":n(prior,"ms"),"mg":n(prior,"mg"),"forward_return_pct":n(prior,"forward_return_pct"),"original_snoa":n(prior,"snoa"),"original_ey":n(prior,"ey"),"original_roc":n(prior,"roc"),"original_altman_z":n(prior,"altman_z")})
 benchmarks={}
 for r in read(root/"MULTI_SNAPSHOT_STRATEGY_COMPARISON.csv"):benchmarks.setdefault(r["snapshot_date"],float(r["spy_return_pct"]))
 strategies=[];factors=("nwc_to_assets","sta","snoa_debt_only","cfoa","altman_z_operating_income","bm","earnings_yield_operating_income","roc_operating_income","ms","mg")
 for date in DATES:
  group=[r for r in results if r["snapshot_date"]==date];ranks={f:percentile(group,f,f in ("sta","snoa_debt_only")) for f in factors}
  for r in group:
   for f in factors:r[f+"_percentile"]=ranks[f][r["ticker"]]
   r["risk_score"]=.10*r["nwc_to_assets_percentile"]+.15*r["sta_percentile"]+.15*r["snoa_debt_only_percentile"]+.25*r["cfoa_percentile"]+.35*r["altman_z_operating_income_percentile"]
   r["valuation_score"]=.50*r["bm_percentile"]+.50*r["earnings_yield_operating_income_percentile"]
   r["quality_score"]=.40*r["roc_operating_income_percentile"]+.30*r["ms_percentile"]+.30*r["mg_percentile"]
   r["overall_score"]=(r["risk_score"]+r["valuation_score"]+r["quality_score"])/3
  for strategy,score in (("Risk","risk_score"),("Valuation","valuation_score"),("Quality","quality_score"),("Overall","overall_score")):
   selected=sorted(group,key=lambda r:r[score],reverse=True)[:3];ret=sum(r["forward_return_pct"] for r in selected)/3;spy=benchmarks[date]
   strategies.append({"snapshot_date":date,"strategy":strategy,"selected_tickers":";".join(r["ticker"] for r in selected),"portfolio_return_pct":ret,"spy_return_pct":spy,"difference_vs_spy_pp":ret-spy})
 return inputs,results,strategies
def write_csv(path,rows):
 with path.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def write_artifacts(root):
 inputs,results,strategies=calculate_from_sources(root)
 write_csv(root/"HARMONIZED_POINT_IN_TIME_INPUTS.csv",inputs);write_csv(root/"HARMONIZED_FACTOR_RESULTS.csv",results);write_csv(root/"HARMONIZED_STRATEGY_COMPARISON.csv",strategies)
 return inputs,results,strategies
if __name__=="__main__":
 root=Path(__file__).resolve().parent;inputs,results,strategies=write_artifacts(root)
 print(f"Rebuilt {len(inputs)} point-in-time inputs, {len(results)} factor rows and {len(strategies)} strategy-period rows.")
