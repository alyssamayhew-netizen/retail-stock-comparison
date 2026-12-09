#!/usr/bin/env python3
"""Preliminary SEC/XBRL and Yahoo price coverage audit for 152 additional US tickers."""
from __future__ import annotations
import argparse, csv, gzip, json, os, time
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
UNIVERSE = ROOT / "retail_company_scores.csv"
PILOT = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}
SNAPSHOTS = [date(y, 7, 1) for y in (2022, 2023, 2024, 2025)]
# Annual-report forms for domestic, foreign-private, and Regulation A issuers.
FORMS = {"10-K", "10-K/A", "10-K405", "10-KT", "10-KT/A",
         "20-F", "20-F/A", "40-F", "40-F/A", "1-K", "1-K/A"}

# Manually verified first public-trading dates for issuers flagged in the first audit.
LISTING_START = {
 "SN": (date(2023,7,31), "https://ir.sharkninja.com/resources/investor-faqs/default.aspx"),
 "MSS": (date(2023,10,5), "https://www.sec.gov/Archives/edgar/data/1892292/000101376223002898/ea186513ex99-2_maison.htm"),
 "SVV": (date(2023,6,29), "https://www.sec.gov/Archives/edgar/data/1883313/000188331323000017/svv-20230930.htm"),
 "PTRN": (date(2025,9,19), "https://www.sec.gov/Archives/edgar/data/1811935/000181193526000013/ptrn-20251231.htm"),
 "BOBS": (date(2026,2,5), "https://ir.mybobs.com/company-information/faq"),
}

# Query Yahoo with the current GIFT symbol across the full history first. Some
# providers consolidate a renamed issuer's price history under its current
# symbol. Retain RSTN as a fallback for pre-change dates if GIFT lacks them.
PRICE_TICKER_HISTORY = {
 "GIFT": [("GIFT", date.min, date.max),
          ("RSTN", date.min, date(2024,10,27))]
}
DURATION = {
 "net_income":["NetIncomeLoss","ProfitLoss"],
 "operating_cash_flow":["NetCashProvidedByUsedInOperatingActivities","CashFlowsFromUsedInOperatingActivities"],
 "capex":["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets","PurchaseOfPropertyPlantAndEquipment"],
 "gross_profit":["GrossProfit"],
 "revenue":["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet","Revenue"],
 "operating_income":["OperatingIncomeLoss","OperatingProfitLoss"],
}
INSTANT = {
 "current_assets":["AssetsCurrent","CurrentAssets"], "current_liabilities":["LiabilitiesCurrent","CurrentLiabilities"],
 "total_assets":["Assets"],
 "cash":["CashAndCashEquivalentsAtCarryingValue","CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents","CashAndCashEquivalents"],
 "short_term_investments":["ShortTermInvestments","MarketableSecuritiesCurrent"],
 "retained_earnings":["RetainedEarningsAccumulatedDeficit","RetainedEarnings"],
 "equity":["StockholdersEquity","StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest","Equity"],
 "minority_interest":["MinorityInterest","NoncontrollingInterests"],
 "preferred_stock":["PreferredStockValue","PreferredStockCarryingValue","PreferredStockIncludingAdditionalPaidInCapital"],
 "net_ppe":["PropertyPlantAndEquipmentNet","PropertyPlantAndEquipment"],
 "current_debt":["ShortTermBorrowings","LongTermDebtCurrent","BorrowingsCurrent"],
 "long_term_debt":["LongTermDebtNoncurrent","LongTermDebt","BorrowingsNoncurrent"],
 "total_liabilities":["Liabilities"],
}
GROUPS={**DURATION,**INSTANT}

def decode_json_response(raw):
    # SEC endpoints may return gzip-compressed bytes when compression is requested.
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return json.loads(raw.decode("utf-8"))


def get_json(url, ua, timeout=60):
    req=Request(url,headers={"User-Agent":ua,"Accept-Encoding":"gzip, deflate"})
    with urlopen(req,timeout=timeout) as response:
        return decode_json_response(response.read())

def universe():
    with UNIVERSE.open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    out=[{"ticker":r["Ticker"].strip().upper(),"company":r["Company"].strip(),
          "category":r["Category_Universe"].strip()} for r in rows
         if r.get("Country","").strip()=="United States" and r["Ticker"].strip().upper() not in PILOT]
    tickers=[r["ticker"] for r in out]
    if len(out)!=152 or len(set(tickers))!=152:
        raise ValueError(f"Expected 152 unique additional US tickers; got {len(out)} rows, {len(set(tickers))} unique.")
    return out

def ticker_map(payload):
    fields,data=payload.get("fields",[]),payload.get("data",[])
    required=("cik","name","ticker","exchange")
    if any(x not in fields for x in required): raise ValueError("SEC ticker file missing expected fields")
    pos={x:fields.index(x) for x in required}; result=defaultdict(list)
    for row in data:
        ticker=str(row[pos["ticker"]]).strip().upper()
        if ticker: result[ticker].append({"cik":str(row[pos["cik"]]).zfill(10),
            "sec_name":str(row[pos["name"]]).strip(),"exchange":str(row[pos["exchange"]]).strip()})
    return result

def filings_from_submissions(payload):
    """Read recent submissions plus every SEC continuation file (older history)."""
    filing_data=payload.get("filings",{})
    blocks=[filing_data.get("recent",{})]
    return filings_from_blocks(blocks)


def filings_from_blocks(blocks):
    keys=("form","filingDate","reportDate","accessionNumber","primaryDocument")
    out=[]
    for block in blocks:
        n=min((len(block.get(k,[])) for k in keys),default=0)
        for i in range(n):
            form,filed,report=block["form"][i],block["filingDate"][i],block["reportDate"][i]
            if form in FORMS and filed and report:
                out.append({"form":form,"filed":filed,"report_end":report,
                            "accession":block["accessionNumber"][i],"document":block["primaryDocument"][i]})
    return out


def complete_filing_history(payload, ua):
    filing_data=payload.get("filings",{})
    blocks=[filing_data.get("recent",{})]
    for item in filing_data.get("files",[]):
        name=item.get("name")
        if name:
            blocks.append(get_json(f"https://data.sec.gov/submissions/{name}",ua))
    return filings_from_blocks(blocks)

def eligible_filing(rows, cutoff):
    valid=[]
    for r in rows:
        try: filed,period=date.fromisoformat(r["filed"]),date.fromisoformat(r["report_end"])
        except ValueError: continue
        if filed<=cutoff and period<=cutoff: valid.append(r)
    return max(valid,key=lambda r:(r["filed"],r["report_end"]),default=None)

def fact_coverage(payload,cutoff):
    # Check standard US-GAAP and IFRS candidate tags. Retain currency units so
    # foreign-currency observations are visible but never silently normalized.
    fact_sets=payload.get("facts",{}); result={}
    for group,tags in GROUPS.items():
        found,periods,units_found=set(),set(),set()
        for taxonomy in ("us-gaap","ifrs-full"):
            concepts=fact_sets.get(taxonomy,{})
            for tag in tags:
                for unit,observations in concepts.get(tag,{}).get("units",{}).items():
                    if not (len(unit)==3 and unit.isalpha() and unit.isupper()): continue
                    for r in observations:
                        if r.get("form") not in FORMS or not r.get("filed") or not r.get("end"): continue
                        try:
                            filed,end=date.fromisoformat(r["filed"]),date.fromisoformat(r["end"])
                            start=date.fromisoformat(r["start"]) if r.get("start") else None
                        except ValueError: continue
                        if filed>cutoff or end>cutoff: continue
                        if group in DURATION:
                            if start is None or not 330<=(end-start).days<=400: continue
                        elif start is not None: continue
                        found.add(f"{taxonomy}:{tag}"); periods.add(r["end"]); units_found.add(unit)
        result[group]={"tags":sorted(found),"periods":len(periods),"units":sorted(units_found),"present":bool(found)}
    return result

def yahoo_prices(ticker,ua):
    p1=int(datetime(2022,6,25,tzinfo=timezone.utc).timestamp())
    p2=int(datetime(2026,7,12,tzinfo=timezone.utc).timestamp())
    symbol_ranges=PRICE_TICKER_HISTORY.get(ticker,[(ticker,date.min,date.max)])
    all_dates=set(); date_symbols={}; errors=[]
    for symbol,valid_from,valid_through in symbol_ranges:
        url=f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol,safe='')}?period1={p1}&period2={p2}&interval=1d&events=div%2Csplits"
        try:
            payload=get_json(url,ua,45); results=payload.get("chart",{}).get("result") or []
            if not results:
                err=(payload.get("chart",{}).get("error") or {}).get("description","")
                errors.append(f"{symbol}: {str(err)[:120]}"); continue
            item=results[0]; ts=item.get("timestamp") or []
            adj=(item.get("indicators",{}).get("adjclose") or [{}])[0].get("adjclose") or []
            for stamp,value in zip(ts,adj):
                if value is None: continue
                d=datetime.fromtimestamp(stamp,timezone.utc).date()
                if not valid_from<=d<=valid_through: continue
                all_dates.add(d); date_symbols.setdefault(d,symbol)
        except (HTTPError,URLError,TimeoutError,json.JSONDecodeError) as exc:
            errors.append(f"{symbol}: {str(exc)[:120]}")
    return {"status":"OK" if all_dates else ("YAHOO_REQUEST_ERROR" if errors else "NO_YAHOO_CHART"),
            "detail":"; ".join(errors)[:180],"dates":sorted(all_dates),"date_symbols":date_symbols}

def next_session(dates,target):
    return next((d for d in dates if target<=d<=target+timedelta(days=7)),None)

def listing_metadata(ticker):
    return LISTING_START.get(ticker,(None,""))

def price_ticker_for_date(ticker,price_date,price_data):
    if not price_date: return ""
    return price_data.get("date_symbols",{}).get(price_date,ticker)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--user-agent",default=os.environ.get("SEC_USER_AGENT",""))
    p.add_argument("--output-dir",type=Path,default=ROOT/"research"/"us_152_coverage_audit")
    p.add_argument("--delay",type=float,default=.20)
    a=p.parse_args()
    if not a.user_agent or "@" not in a.user_agent:
        p.error("Set SEC_USER_AGENT to an identifying name and contact email; placeholders are not used.")
    companies=universe(); print(f"Auditing {len(companies)} tickers across {len(SNAPSHOTS)} snapshots.")
    index=ticker_map(get_json("https://www.sec.gov/files/company_tickers_exchange.json",a.user_agent))
    a.output_dir.mkdir(parents=True,exist_ok=True); cache={}; detail=[]
    for n,c in enumerate(companies,1):
        t=c["ticker"]; matches=index.get(t,[])
        if len(matches)==0: status,cik,name,exchange="NO_CURRENT_SEC_TICKER_MATCH","","",""
        elif len(matches)>1: status,cik,name,exchange="AMBIGUOUS_SEC_TICKER_MATCH","","; ".join(x["sec_name"] for x in matches),""
        else: status,cik,name,exchange="MATCHED_CURRENT_SEC_TICKER_REVIEW_NAME",matches[0]["cik"],matches[0]["sec_name"],matches[0]["exchange"]
        filings=[]; facts={}; prices={"status":"NOT_CHECKED","detail":"","dates":[]}; error=""
        if cik:
            try:
                if cik not in cache:
                    if n>1: time.sleep(max(0,a.delay))
                    sub=get_json(f"https://data.sec.gov/submissions/CIK{cik}.json",a.user_agent)
                    filings=complete_filing_history(sub,a.user_agent)
                    facts=get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json",a.user_agent)
                    cache[cik]=(filings,facts)
                filings,facts=cache[cik]
            except (HTTPError,URLError,TimeoutError,json.JSONDecodeError) as exc: error=str(exc)[:180]
        prices=yahoo_prices(t,a.user_agent)
        time.sleep(max(0,a.delay))
        for snap in SNAPSHOTS:
            filing=eligible_filing(filings,snap) if filings else None
            cov=fact_coverage(facts,snap) if facts else {}
            start=next_session(prices["dates"],snap) if prices["dates"] else None
            anniversary=date(snap.year+1,snap.month,snap.day)
            end=next_session(prices["dates"],anniversary) if prices["dates"] else None
            detail.append({
             "ticker":t,"company":c["company"],"category":c["category"],"sec_mapping_status":status,
             "cik":cik,"sec_name":name,"exchange":exchange,"snapshot_date":snap.isoformat(),
             "eligible_annual_report_form":filing["form"] if filing else "",
             "eligible_annual_report_filing_date":filing["filed"] if filing else "",
             "eligible_annual_report_period_end":filing["report_end"] if filing else "",
             "eligible_annual_report_accession":filing["accession"] if filing else "",
             "eligible_annual_report_primary_document":filing["document"] if filing else "",
             "sec_request_error":error,"fact_groups_present":sum(v["present"] for v in cov.values()),
             "fact_groups_total":len(GROUPS),
             "fact_group_coverage":";".join(f"{k}:{','.join(v['tags']) or 'MISSING'} [units={','.join(v['units'])}]" for k,v in cov.items()),
             "four_year_history_groups":";".join(k for k,v in cov.items() if v["periods"]>=4),
             "yahoo_price_status":prices["status"],"yahoo_price_detail":prices["detail"],
             "listing_start_date":listing_metadata(t)[0].isoformat() if listing_metadata(t)[0] else "",
             "listing_start_source":listing_metadata(t)[1],
             "publicly_listed_at_snapshot":not listing_metadata(t)[0] or snap>=listing_metadata(t)[0],
             "adjusted_close_start_date":start.isoformat() if start else "",
             "adjusted_close_start_ticker":price_ticker_for_date(t,start,prices),
             "adjusted_close_anniversary_date":end.isoformat() if end else "",
             "adjusted_close_anniversary_ticker":price_ticker_for_date(t,end,prices),
             "adjusted_close_start_available":bool(start),"adjusted_close_anniversary_available":bool(end),
             "adjusted_close_start_status":"PRE_LISTING" if listing_metadata(t)[0] and snap<listing_metadata(t)[0] else ("OK" if start else "MISSING"),
             "adjusted_close_anniversary_status":"PRE_LISTING" if listing_metadata(t)[0] and anniversary<listing_metadata(t)[0] else ("OK" if end else "MISSING")})
        print(f"[{n}/{len(companies)}] {t}: {status}; price={prices['status']}")
    detail_path=a.output_dir/"US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv"
    with detail_path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(detail[0])); w.writeheader(); w.writerows(detail)
    summary=[]
    for c in companies:
        rows=[r for r in detail if r["ticker"]==c["ticker"]]
        summary.append({**c,"sec_mapping_status":rows[0]["sec_mapping_status"],"cik":rows[0]["cik"],
          "sec_name":rows[0]["sec_name"],"exchange":rows[0]["exchange"],
          "snapshots_with_eligible_annual_report":sum(bool(r["eligible_annual_report_filing_date"]) for r in rows),
          "snapshots_with_both_price_endpoints":sum(r["adjusted_close_start_available"] and r["adjusted_close_anniversary_available"] for r in rows),
          "snapshots_before_public_listing":sum(not r["publicly_listed_at_snapshot"] for r in rows),
          "snapshots_with_any_four_year_fact_history":sum(bool(r["four_year_history_groups"]) for r in rows),
          "sec_request_error":rows[0]["sec_request_error"]})
    summary_path=a.output_dir/"US_152_COVERAGE_COMPANY_SUMMARY.csv"
    with summary_path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0])); w.writeheader(); w.writerows(summary)
    counts=defaultdict(int)
    for r in summary: counts[r["sec_mapping_status"]]+=1
    report=["# US 152-company historical coverage audit","",
      "Preliminary diagnostic for the 152 additional US tickers; the six-company pilot is excluded.","",
      "## Scope","",
      "- Snapshots: July 1, 2022, 2023, 2024 and 2025.",
      "- SEC issuer matching: exact ticker match against the current SEC ticker/exchange file.",
      "- Filing coverage: latest eligible 10-K, 20-F, 40-F, or 1-K annual/transition report with filing date and report period end on/before each snapshot.",
      "- Financial coverage: candidate US-GAAP and IFRS XBRL tag presence; not proof of semantic comparability or formula readiness.",
      "- Price coverage: Yahoo adjusted-close observation on/after each snapshot and one-year anniversary, within seven calendar days; documented ticker aliases and pre-IPO periods are identified.","",
      "## SEC issuer matching",""]+[f"- {k}: {v}" for k,v in sorted(counts.items())]+[
      "","## Limitations","",
      "- SEC ticker associations are current, not a historical ticker ledger. Unmatched issuers need historical identity evidence.",
      "- Company Facts contains standard taxonomy facts only; issuer-specific extensions and statement presentation require review.",
      "- IFRS tags are diagnostic candidates only; currency units and accounting bases must not be combined without normalization.",
      "- IPO dates are manually sourced for flagged issuers and recorded with source URLs in the detailed CSV.",
      "- Tag presence does not validate debt/lease treatment, preferred stock, share counts, historical market capitalization, or formula semantics.",
      "- Yahoo endpoint coverage is indicative, not a verified total-return series; adjusted prices may be revised.",
      "- Current-universe survivorship bias remains. This audit does not reconstruct a point-in-time universe.",
      "- No factor scores, rankings, strategy returns, or investment conclusions are produced.","",
      "## Outputs","","- US_152_COVERAGE_COMPANY_SUMMARY.csv","- US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv"]
    (a.output_dir/"US_152_COVERAGE_AUDIT.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"Saved outputs to {a.output_dir}")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
