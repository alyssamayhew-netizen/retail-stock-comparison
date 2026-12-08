"""Small, transparent two-factor historical ranking pilot.

This is not the complete Store Risk strategy. It ranks the six-company
July 1, 2025 sample using NWC/total assets (higher is better) and STA
(lower is better), then measures equal-weight top-three forward returns.
"""
from __future__ import annotations
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINANCIALS = ROOT / "SEC_PILOT_2025_VERIFIED_INPUTS.csv"
PRICES = ROOT / "YAHOO_PRICE_PILOT_2025_2026.csv"
OUTPUT = ROOT / "TWO_FACTOR_RISK_PILOT_2025_2026.csv"
SUMMARY = ROOT / "TWO_FACTOR_RISK_PILOT_2025_2026.md"
EXPECTED = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}
BENCHMARK = "SPY"
TOP_N = 3


def percentile_ranks(values: dict[str, float], higher_is_better: bool) -> dict[str, float]:
    """Cross-sectional percentile ranks; ties receive their average rank."""
    ordered = sorted(values.items(), key=lambda item: item[1], reverse=not higher_is_better)
    result = {}
    i = 0
    n = len(ordered)
    while i < n:
        j = i + 1
        while j < n and ordered[j][1] == ordered[i][1]:
            j += 1
        average_rank = ((i + 1) + j) / 2
        percentile = average_rank / n * 100
        for ticker, _ in ordered[i:j]:
            result[ticker] = percentile
        i = j
    return result


def load_inputs():
    with FINANCIALS.open(newline="", encoding="utf-8") as f:
        financials = {r["ticker"]: r for r in csv.DictReader(f)}
    with PRICES.open(newline="", encoding="utf-8") as f:
        prices = {r["ticker"]: r for r in csv.DictReader(f)}
    if set(financials) != EXPECTED:
        raise ValueError(f"Unexpected financial universe: {sorted(financials)}")
    if set(prices) != EXPECTED | {BENCHMARK}:
        raise ValueError(f"Unexpected price universe: {sorted(prices)}")
    return financials, prices


def build_results(financials, prices):
    nwc = {t: float(r["nwc_to_assets"]) for t, r in financials.items()}
    sta = {t: float(r["sta"]) for t, r in financials.items()}
    nwc_pct = percentile_ranks(nwc, higher_is_better=True)
    sta_pct = percentile_ranks(sta, higher_is_better=False)
    returns = {t: float(prices[t]["adjusted_return_pct"]) for t in EXPECTED}
    ranked = []
    for ticker in EXPECTED:
        score = (nwc_pct[ticker] + sta_pct[ticker]) / 2
        ranked.append({
            "ticker": ticker,
            "nwc_to_assets_pct": nwc[ticker] * 100,
            "sta_pct": sta[ticker] * 100,
            "nwc_percentile": nwc_pct[ticker],
            "sta_percentile": sta_pct[ticker],
            "two_factor_score": score,
            "forward_return_pct": returns[ticker],
        })
    ranked.sort(key=lambda r: (-r["two_factor_score"], r["ticker"]))
    for rank, row in enumerate(ranked, 1):
        row["rank"] = rank
        row["selected_top_three"] = rank <= TOP_N
    portfolio_return = sum(r["forward_return_pct"] for r in ranked[:TOP_N]) / TOP_N
    benchmark_return = float(prices[BENCHMARK]["adjusted_return_pct"])
    return ranked, portfolio_return, benchmark_return


def write_outputs(ranked, portfolio_return, benchmark_return):
    fields = ["rank", "ticker", "nwc_to_assets_pct", "sta_pct", "nwc_percentile",
              "sta_percentile", "two_factor_score", "selected_top_three", "forward_return_pct"]
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in ranked:
            writer.writerow({k: (f"{row[k]:.6f}" if isinstance(row[k], float) else row[k]) for k in fields})
    selected = ", ".join(r["ticker"] for r in ranked[:TOP_N])
    text = f"""# Two-factor Risk pilot: July 1, 2025 to July 1, 2026

**Status:** exploratory proof-of-concept, not a validated full-strategy backtest.

## Method
- Universe: WMT, TGT, HD, LOW, COST, AZO (six current-app US companies).
- Snapshot: July 1, 2025; the financial inputs were filed before that date.
- Factors: NWC / Total Assets (higher is better) and STA (lower is better).
- Each factor is converted to a cross-sectional percentile among these six stocks; the two percentiles are equally weighted.
- Portfolio: equal-weight the top three ranked stocks, held for approximately 12 months.
- Returns: Yahoo adjusted-close endpoint ratios, including dividend and split adjustments; no dividends are added a second time.
- Benchmark: SPY adjusted-close return over the same dates.

## Result
- Top three: {selected}
- Equal-weight top-three return: **{portfolio_return:.4f}%**
- SPY return: **{benchmark_return:.4f}%**
- Difference versus SPY: **{portfolio_return - benchmark_return:+.4f} percentage points**

## Ranked observations
| Rank | Ticker | NWC/TA | STA | Two-factor score | Forward return |
|---:|---|---:|---:|---:|---:|
"""
    for r in ranked:
        text += f"| {r['rank']} | {r['ticker']} | {r['nwc_to_assets_pct']:.2f}% | {r['sta_pct']:.2f}% | {r['two_factor_score']:.2f} | {r['forward_return_pct']:.2f}% |\n"
    text += """
## Important limitations
- This tests only two formulas, not the complete Risk strategy or any Valuation, Quality, or Overall strategy.
- The six-company sample is selected from today's app universe and is survivorship/current-universe biased.
- Six observations are far too few to establish predictive power or statistical significance.
- The equal-weight top-three rule is a simple demonstration choice, not an optimized or recommended portfolio.
- Yahoo is an unofficial price source and may revise historical adjusted prices.
- No transaction costs, taxes, slippage, or intraperiod portfolio risk are modeled.
- This is not investment advice and must not be presented as evidence of repeatable outperformance.
"""
    SUMMARY.write_text(text, encoding="utf-8")


def main():
    financials, prices = load_inputs()
    ranked, portfolio_return, benchmark_return = build_results(financials, prices)
    write_outputs(ranked, portfolio_return, benchmark_return)
    print(f"Top-three return: {portfolio_return:.4f}%")
    print(f"SPY return: {benchmark_return:.4f}%")
    print(f"Wrote {OUTPUT.name} and {SUMMARY.name}")


if __name__ == "__main__":
    main()
