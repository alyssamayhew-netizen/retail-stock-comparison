# Historical ticker / issuer source assessment

Research checked 2026-12-06. Scope: no paid subscriptions; US-listed common stocks for backtest V1.

## Finding

There is no single free, public, comprehensive historical ticker-to-CIK master file that solves the entire problem. The practical free approach is a layered evidence pipeline, with explicit coverage boundaries.

## Best free building blocks

### 1. Alpha Vantage LISTING_STATUS — point-in-time listing universe from 2010

Official docs: https://www.alphavantage.co/documentation/ (Listing & Delisting Status Utility).

- Requires a free API key.
- `function=LISTING_STATUS` returns CSV.
- `state=active` or `state=delisted`.
- `date=YYYY-MM-DD` returns active/delisted listings as of that historical date; docs say any date after 2010-01-01.
- Fields include symbol, name, exchange, asset type, IPO date, delisting date and status.
- Free plan is described as 25 requests/day by current secondary documentation; verify current account limits before scheduling.
- Key limitation: it is a point-in-time ticker universe, not a CIK crosswalk. It does not preserve every old ticker after a rename: the provider may show the issuer under its current symbol with the original IPO date. It also does not cover OTC in the observed file described by the source.

Use: candidate universe and listing-status cross-check from 2010 onward, not the issuer identity authority.

### 2. SEC EDGAR — authoritative issuer CIK and dated filing evidence from 1994

Official SEC guide: https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data

- Public EDGAR filing indexes run from 1994Q3 onward and include company name, form type, CIK, filing date and accession path.
- CIKs are unique and never recycled.
- SEC submissions and XBRL data APIs are public; use a declared User-Agent and respect SEC fair-access rules (currently 10 requests/second).
- SEC's current company ticker association files are periodically updated for EDGAR search and explicitly are not guaranteed for accuracy or scope. Do not use them as a historical ledger.
- XBRL annual-report cover pages can provide filed trading-symbol/security information for issuers and dates where that tagged information is present. Availability and coverage must be measured rather than assumed.
- Form 25 / 25-NSE filings are primary evidence for delisting events. SEC's guide explains Form 25-NSE and the searchable Form 25 archive: https://www.sec.gov/rules-regulations/exchange-delistings

Use: issuer CIK, filing-date evidence, dated symbol observations from filings, and delisting event evidence. It is the backbone of the crosswalk.

### 3. Public delisted-equity GitHub datasets — supplementary seed only

Repository: https://github.com/YLiu95/delisted-equity-data

Its own provenance states the US portion is about 461 SEC EDGAR Form 25/15-based records from 2008–2026, plus roughly 50 curated notable pre-2009 cases. The author explicitly says this is not exhaustive and a complete US delisting history requires licensed datasets. It may be useful as a seed list for validation, but must not be treated as complete or as a universal ticker history. The repository has only four commits and the raw source files are git-ignored, so the reproducible public artifact and source-level auditability need further checking before adoption.

### 4. Paid options ruled out for this project

- Massive/Polygon: free Stocks Basic is listed at $0 but only two years of historical reference data; deeper point-in-time ticker history requires paid tiers. Not suitable for a long history without subscription.
- EODHD: free plan is limited to 20 API calls/day and one year of EOD history; historical delisted symbol data and symbol-change history require paid plan access.
- Norgate, CRSP/Compustat and exchange Daily List products are paid and outside project constraints.

OpenFIGI is free and can map identifiers, including unlisted equities when requested, but it is not a dated ticker history ledger; a current ticker query cannot safely prove who held that symbol years ago.

## Recommended V1 method

1. Build dated US candidate universes from Alpha Vantage snapshots for selected annual rebalance dates from 2010 onward (two calls per snapshot: active + delisted; keep only common stocks).
2. Obtain CIK from SEC filing evidence, preferring a filing whose cover page explicitly reports the trading symbol and whose acceptance date is no later than the relevant rebalance date.
3. Use SEC Form 25/25-NSE and Form 15 filings to supplement delisting dates and historical issuer evidence. Keep filing date separate from effective delisting date.
4. For each ticker/CIK/date interval, store source URL/accession, filed date, observed symbol, exchange, security class, evidence method and confidence. Do not automatically merge on company name alone.
5. Treat missing CIK, ambiguous ticker reuse, share-class mismatch, OTC coverage gaps and missing historical symbol intervals as unresolved; exclude unresolved securities from a scored backtest year or mark that year unavailable.
6. Audit universe coverage by year and sample-check against filings before calculating performance.

## Important limitation

The Alpha Vantage point-in-time universe begins after 2010; SEC EDGAR begins in 1994 but its standard ticker files are current-only. SEC filing evidence can extend the identity history earlier for individual issuers, but this is not a guarantee of a complete all-ticker historical universe. Therefore, a truly survivorship-controlled retail backtest before 2010 is not yet supported by a verified free source. Even from 2010 onward, the candidate universe needs empirical coverage checks and SEC identity reconciliation before any returns are published.

No paid account, API key, or subscription has been created or purchased as part of this research.
