#!/usr/bin/env python3
"""SEC/XBRL coverage and company-level historical return backtest for 152 additional US tickers."""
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
    all_dates=set(); date_symbols={}; prices_by_date={}; errors=[]
    for symbol,valid_from,valid_through in symbol_ranges:
        url=f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol,safe='')}?period1={p1}&period2={p2}&interval=1d&events=div%2Csplits"
        try:
            payload=get_json(url,ua,45); results=payload.get("chart",{}).get("result") or []
            if not results:
                err=(payload.get("chart",{}).get("error") or {}).get("description","")
                errors.append(f"{symbol}: {str(err)[:120]}"); continue
            item=results[0]; ts=item.get("timestamp") or []
            adj=(item.get("indicators",{}).get("adjclose") or [{}])[0].get("adjclose") or []
            close=(item.get("indicators",{}).get("quote") or [{}])[0].get("close") or []
            for i,(stamp,adj_value) in enumerate(zip(ts,adj)):
                close_value=close[i] if i<len(close) else None
                if adj_value is None: continue
                d=datetime.fromtimestamp(stamp,timezone.utc).date()
                if not valid_from<=d<=valid_through: continue
                all_dates.add(d)
                date_key=d.isoformat()
                if date_key not in prices_by_date:
                    date_symbols[d]=symbol
                    prices_by_date[date_key]={"adjusted_close":float(adj_value),
                                       "close":float(close_value) if close_value is not None else None,
                                       "ticker":symbol}
        except (HTTPError,URLError,TimeoutError,json.JSONDecodeError) as exc:
            errors.append(f"{symbol}: {str(exc)[:120]}")
    return {"status":"OK" if all_dates else ("YAHOO_REQUEST_ERROR" if errors else "NO_YAHOO_CHART"),
            "detail":"; ".join(errors)[:180],"dates":sorted(all_dates),
            "date_symbols":date_symbols,"prices":prices_by_date}


def adjusted_total_return_pct(start_adjusted_close,end_adjusted_close):
    """Return split/dividend-adjusted holding-period return in percent."""
    if start_adjusted_close is None or end_adjusted_close is None:
        return None
    start=float(start_adjusted_close); end=float(end_adjusted_close)
    if start<=0 or end<=0:
        return None
    return (end/start-1.0)*100.0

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
    benchmark_prices=yahoo_prices("SPY",a.user_agent)
    if not benchmark_prices["dates"]:
        raise RuntimeError("Yahoo Finance returned no SPY benchmark prices.")
    for n,c in enumerate(companies,1):
        t=c["ticker"]; matches=index.get(t,[])
        if len(matches)==0: status,cik,name,exchange="NO_CURRENT_SEC_TICKER_MATCH","","",""
        elif len(matches)>1: status,cik,name,exchange="AMBIGUOUS_SEC_TICKER_MATCH","","; ".join(x["sec_name"] for x in matches),""
        else: status,cik,name,exchange="MATCHED_CURRENT_SEC_TICKER_REVIEW_NAME",matches[0]["cik"],matches[0]["sec_name"],matches[0]["exchange"]
        filings=[]; facts={}; prices={"status":"NOT_CHECKED","detail":"","dates":[],"date_symbols":{},"prices":{}}; error=""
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
            start_observation=prices.get("prices",{}).get(start.isoformat(),{}) if start else {}
            end_observation=prices.get("prices",{}).get(end.isoformat(),{}) if end else {}
            listed=not listing_metadata(t)[0] or snap>=listing_metadata(t)[0]
            start_adjusted=start_observation.get("adjusted_close")
            end_adjusted=end_observation.get("adjusted_close")
            company_return=adjusted_total_return_pct(start_adjusted,end_adjusted) if listed else None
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
             "start_adjusted_close":start_adjusted if start_adjusted is not None else "",
             "anniversary_adjusted_close":end_adjusted if end_adjusted is not None else "",
             "company_total_return_pct":company_return if company_return is not None else "",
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

    # Build a company-level one-year return panel and an equal-weight current-
    # universe reference portfolio. This is not a factor-ranked strategy.
    benchmark_by_snapshot={}
    for snap in SNAPSHOTS:
        anniversary=date(snap.year+1,snap.month,snap.day)
        b_start=next_session(benchmark_prices["dates"],snap)
        b_end=next_session(benchmark_prices["dates"],anniversary)
        b_start_obs=benchmark_prices.get("prices",{}).get(b_start.isoformat(),{}) if b_start else {}
        b_end_obs=benchmark_prices.get("prices",{}).get(b_end.isoformat(),{}) if b_end else {}
        benchmark_by_snapshot[snap.isoformat()]={
            "start_date":b_start.isoformat() if b_start else "",
            "end_date":b_end.isoformat() if b_end else "",
            "return_pct":adjusted_total_return_pct(b_start_obs.get("adjusted_close"),b_end_obs.get("adjusted_close")),
        }

    backtest_rows=[]
    for row in detail:
        benchmark=benchmark_by_snapshot.get(row["snapshot_date"],{})
        company_return=row["company_total_return_pct"]
        spy_return=benchmark.get("return_pct")
        backtest_rows.append({
            "ticker":row["ticker"],"company":row["company"],"category":row["category"],
            "snapshot_date":row["snapshot_date"],
            "entry_date":row["adjusted_close_start_date"],
            "exit_date":row["adjusted_close_anniversary_date"],
            "entry_adjusted_close":row["start_adjusted_close"],
            "exit_adjusted_close":row["anniversary_adjusted_close"],
            "company_total_return_pct":company_return,
            "spy_entry_date":benchmark.get("start_date",""),
            "spy_exit_date":benchmark.get("end_date",""),
            "spy_total_return_pct":spy_return if spy_return is not None else "",
            "excess_return_vs_spy_pp":float(company_return)-float(spy_return) if company_return!="" and spy_return is not None else "",
            "price_source":"Yahoo Finance chart API adjusted close; unofficial and revisable",
            "return_convention":"Adjusted close includes split/dividend adjustments; dividends are not added separately",
            "status":"OK" if company_return!="" else ("PRE_LISTING" if not row["publicly_listed_at_snapshot"] else "MISSING_ENDPOINT"),
        })
    backtest_path=a.output_dir/"US_152_COMPANY_BACKTEST_RETURNS.csv"
    with backtest_path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(backtest_rows[0])); w.writeheader(); w.writerows(backtest_rows)

    company_backtest_summary=[]
    for c in companies:
        rows=[r for r in backtest_rows if r["ticker"]==c["ticker"]]
        valid=[float(r["company_total_return_pct"]) for r in rows if r["company_total_return_pct"]!=""]
        compounded=None
        if len(valid)==len(SNAPSHOTS):
            compounded=1.0
            for value in valid: compounded*=1.0+value/100.0
            compounded=(compounded-1.0)*100.0
        ordered=sorted(valid)
        median=(ordered[len(ordered)//2] if len(ordered)%2 else
                (ordered[len(ordered)//2-1]+ordered[len(ordered)//2])/2 if ordered else "")
        company_backtest_summary.append({
            "ticker":c["ticker"],"company":c["company"],"category":c["category"],
            "periods_with_return":len(valid),"periods_tested":len(SNAPSHOTS),
            "average_annual_return_pct":sum(valid)/len(valid) if valid else "",
            "median_annual_return_pct":median,
            "compounded_return_all_four_periods_pct":compounded if compounded is not None else "",
            "best_annual_return_pct":max(valid) if valid else "",
            "worst_annual_return_pct":min(valid) if valid else "",
            "periods_beating_spy":sum(float(r["excess_return_vs_spy_pp"])>0 for r in rows if r["excess_return_vs_spy_pp"]!=""),
        })
    company_summary_path=a.output_dir/"US_152_COMPANY_BACKTEST_SUMMARY.csv"
    with company_summary_path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(company_backtest_summary[0])); w.writeheader(); w.writerows(company_backtest_summary)

    universe_period_summary=[]
    for snap in SNAPSHOTS:
        rows=[r for r in backtest_rows if r["snapshot_date"]==snap.isoformat() and r["company_total_return_pct"]!=""]
        values=[float(r["company_total_return_pct"]) for r in rows]
        spy=benchmark_by_snapshot[snap.isoformat()]["return_pct"]
        ordered=sorted(values)
        median=(ordered[len(ordered)//2] if len(ordered)%2 else
                (ordered[len(ordered)//2-1]+ordered[len(ordered)//2])/2 if ordered else "")
        universe_period_summary.append({
            "snapshot_date":snap.isoformat(),"companies_with_returns":len(values),"companies_in_universe":len(companies),
            "equal_weight_universe_return_pct":sum(values)/len(values) if values else "",
            "median_company_return_pct":median,
            "companies_beating_spy":sum(float(r["excess_return_vs_spy_pp"])>0 for r in rows if r["excess_return_vs_spy_pp"]!=""),
            "spy_total_return_pct":spy if spy is not None else "",
            "equal_weight_excess_vs_spy_pp":sum(values)/len(values)-spy if values and spy is not None else "",
        })
    universe_summary_path=a.output_dir/"US_152_UNIVERSE_BACKTEST_SUMMARY.csv"
    with universe_summary_path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(universe_period_summary[0])); w.writeheader(); w.writerows(universe_period_summary)

    valid_observations=sum(r["company_total_return_pct"]!="" for r in backtest_rows)
    complete_companies=sum(r["periods_with_return"]==len(SNAPSHOTS) for r in company_backtest_summary)
    backtest_report=[
      "# 152-company company-level historical return backtest","",
      "**Universe:** 152 additional US-listed companies from the current app universe; the six-company factor-strategy pilot is reported separately.",
      "**Periods:** four approximately one-year holding periods beginning July 1, 2022, 2023, 2024 and 2025.",
      "**Price convention:** Yahoo Finance adjusted close, which incorporates split and dividend adjustments; dividends are not added separately.",
      "**Benchmark:** SPY using adjusted close over the same annual windows.","",
      "## Coverage","",
      f"- **{valid_observations} of {len(backtest_rows)}** company-period return observations are available.",
      f"- **{complete_companies} of {len(companies)}** companies have all four annual return observations.",
      f"- The remaining companies have partial or no observations because of listing/price-history limits; missing periods are left blank, not filled with zero.",
      "- Entry and exit use the first available trading session on or after the snapshot and its one-year anniversary, within seven calendar days.","",
      "## Equal-weight current-universe results","",
      "| Snapshot | Companies with returns | Equal-weight return | SPY return | Difference | Companies beating SPY |",
      "|---|---:|---:|---:|---:|---:|",
    ]
    for row in universe_period_summary:
        equal=row["equal_weight_universe_return_pct"]
        spy=row["spy_total_return_pct"]
        diff=row["equal_weight_excess_vs_spy_pp"]
        backtest_report.append(
          f'| {row["snapshot_date"]} | {row["companies_with_returns"]}/{row["companies_in_universe"]} | '
          f'{equal:+.2f}% | {spy:+.2f}% | {diff:+.2f} pp | {row["companies_beating_spy"]} |'
        )
    backtest_report += [
      "","The equal-weight result is the arithmetic average of the available company returns for each year. It is a broad-universe reference portfolio, not a factor-ranked stock-selection strategy. The number of included companies is shown because it varies by period.",
      "","## Important limitations","",
      "- The 152-company universe is drawn from companies in today's app, so current-universe selection and survivorship bias remain.",
      "- The broad panel measures realized company returns; it does not claim to reconstruct historical factor scores or rankings for all 152 companies.",
      "- The four-period factor-strategy comparison for Risk, Valuation, Quality and Overall remains the separate six-company pilot.",
      "- Yahoo adjusted prices are unofficial and may be revised; delisting proceeds may be incomplete.",
      "- No transaction costs, taxes, slippage or cash drag are modelled.",
      "- These results are exploratory and do not establish predictive power or investment merit.","",
      "## Data files","",
      "- US_152_COMPANY_BACKTEST_RETURNS.csv — one row per company and snapshot.",
      "- US_152_COMPANY_BACKTEST_SUMMARY.csv — four-period summary for each company.",
      "- US_152_UNIVERSE_BACKTEST_SUMMARY.csv — equal-weight universe and SPY comparison by year.",
    ]
    (a.output_dir/"US_152_COMPANY_BACKTEST_RESULTS.md").write_text("\n".join(backtest_report)+"\n",encoding="utf-8")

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
      "- Company one-year returns use Yahoo adjusted close; the series is unofficial, may be revised, and may not fully capture delisting proceeds.",
      "- The equal-weight universe return uses companies with available endpoints in each period; the included company count is shown for every period.",
      "- This is a company-level performance backtest of the fixed current universe, not a historical factor-ranking or stock-selection strategy. The six-company factor-strategy pilot remains separate.",
      "- Current-universe survivorship bias remains. This audit does not reconstruct a point-in-time universe.",
      "- No factor scores or rankings are produced for the 152-company audit universe.","",
      "## Outputs","","- US_152_COVERAGE_COMPANY_SUMMARY.csv","- US_152_COVERAGE_BY_TICKER_AND_SNAPSHOT.csv",
      "- US_152_COMPANY_BACKTEST_RETURNS.csv","- US_152_COMPANY_BACKTEST_SUMMARY.csv","- US_152_UNIVERSE_BACKTEST_SUMMARY.csv"]
    (a.output_dir/"US_152_COVERAGE_AUDIT.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"Saved outputs to {a.output_dir}")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
