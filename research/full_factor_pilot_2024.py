"""Reproduce the July 2024 six-stock full-factor research pilot."""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TICKERS = ("WMT", "TGT", "HD", "LOW", "COST", "AZO")
ANNUAL_FILES = {t: ROOT / f"PILOT_2024_{t}_ANNUAL_INPUTS.csv" for t in TICKERS}
SNAPSHOT = ROOT / "PILOT_2024_SNAPSHOT_INPUTS.csv"
PRICES = ROOT / "PILOT_2024_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv"
RESULTS = ROOT / "PILOT_2024_FULL_FACTOR_RESULTS.csv"
STRATEGIES = ROOT / "PILOT_2024_STRATEGY_COMPARISON.csv"
REPORT = ROOT / "PILOT_2024_FULL_FACTOR_COMPARISON.md"

def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def num(row, key):
    return float(row[key])

def percentile_map(rows, key, lower_is_better=False):
    ordered = sorted(rows, key=lambda r: num(r, key), reverse=not lower_is_better)
    result, i, n = {}, 0, len(ordered)
    while i < n:
        j = i + 1
        while j < n and num(ordered[j], key) == num(ordered[i], key):
            j += 1
        percentile = ((i + 1 + j) / 2) / n * 100
        for row in ordered[i:j]:
            result[row["ticker"]] = percentile
        i = j
    return result

def calculate():
    snapshots = read(SNAPSHOT)
    prices = {r["ticker"]: r for r in read(PRICES)}
    annual = {t: sorted(read(path), key=lambda r: int(r["fiscal_year"]), reverse=True)
              for t, path in ANNUAL_FILES.items()}
    rows = []
    for s in snapshots:
        t = s["ticker"]
        a = annual[t]
        ta, ca, cl = num(s, "total_assets_usd_millions"), num(s, "current_assets_usd_millions"), num(s, "current_liabilities_usd_millions")
        cash = num(s, "cash_usd_millions")
        # Match the 2025 pilot: ordinary borrowings/debt only; exclude finance leases.
        debt = (num(s, "short_term_borrowings_usd_millions")
                + num(s, "current_maturities_long_term_debt_usd_millions")
                + num(s, "long_term_debt_usd_millions"))
        common, nci = num(s, "common_stock_equity_usd_millions"), num(s, "noncontrolling_interest_usd_millions")
        preferred, mcap = 0.0, num(s, "market_cap_usd_millions")
        ebit, ppe = num(s, "operating_income_candidate_usd_millions"), num(s, "net_ppe_usd_millions")
        nwc = ca - cl
        snoa = ((ta - cash) - (ta - debt - nci - preferred - common)) / ta
        cfoa = sum(num(r, "free_cash_flow_usd_millions") for r in a) / ta
        altman = (0.012 * nwc / ta + 0.014 * num(s, "retained_earnings_usd_millions") / ta
                  + 0.033 * ebit / ta + 0.006 * mcap / num(s, "total_liabilities_usd_millions")
                  + 0.999 * num(s, "total_revenue_usd_millions") / ta)
        bm = common / mcap
        enterprise_value = mcap + debt - (cash + ca - cl) + preferred + nci
        ey = ebit / enterprise_value
        roc = ebit / (ppe + nwc)
        margins = [num(r, "gross_margin") for r in a]
        mean = sum(margins) / len(margins)
        sample_sd = math.sqrt(sum((x - mean) ** 2 for x in margins) / (len(margins) - 1))
        ms = mean / sample_sd
        mg = (margins[0] / margins[-1]) ** (1 / (len(margins) - 1)) - 1
        rows.append({"ticker": t, "nwc_to_assets": nwc / ta, "sta": num(s, "sta"), "snoa": snoa,
                     "cfoa": cfoa, "altman_z": altman, "bm": bm, "ey": ey, "roc": roc,
                     "ms": ms, "mg": mg, "forward_return_pct": num(prices[t], "total_return_pct")})
    factors = ("nwc_to_assets", "sta", "snoa", "cfoa", "altman_z", "bm", "ey", "roc", "ms", "mg")
    ranks = {f: percentile_map(rows, f, f in ("sta", "snoa")) for f in factors}
    for row in rows:
        for factor in factors:
            row[factor + "_percentile"] = ranks[factor][row["ticker"]]
        row["risk_score"] = (.10 * row["nwc_to_assets_percentile"] + .15 * row["sta_percentile"]
                             + .15 * row["snoa_percentile"] + .25 * row["cfoa_percentile"]
                             + .35 * row["altman_z_percentile"])
        row["valuation_score"] = .50 * row["bm_percentile"] + .50 * row["ey_percentile"]
        row["quality_score"] = .40 * row["roc_percentile"] + .30 * row["ms_percentile"] + .30 * row["mg_percentile"]
        row["overall_score"] = (row["risk_score"] + row["valuation_score"] + row["quality_score"]) / 3
    return rows, prices

def write_artifacts():
    rows, prices = calculate()
    fields = ["ticker", "nwc_to_assets", "sta", "snoa", "cfoa", "altman_z", "bm", "ey", "roc", "ms", "mg",
              "nwc_to_assets_percentile", "sta_percentile", "snoa_percentile", "cfoa_percentile",
              "altman_z_percentile", "bm_percentile", "ey_percentile", "roc_percentile", "ms_percentile",
              "mg_percentile", "risk_score", "valuation_score", "quality_score", "overall_score", "forward_return_pct"]
    with RESULTS.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for row in rows:
            w.writerow({k: row[k] for k in fields})
    spy = num(prices["SPY"], "total_return_pct")
    strategies = []
    for name, score in (("Risk", "risk_score"), ("Valuation", "valuation_score"),
                        ("Quality", "quality_score"), ("Overall", "overall_score")):
        selected = sorted(rows, key=lambda r: r[score], reverse=True)[:3]
        ret = sum(r["forward_return_pct"] for r in selected) / 3
        strategies.append({"strategy": name, "selected_tickers": ";".join(r["ticker"] for r in selected),
                           "portfolio_return_pct": ret, "benchmark_ticker": "SPY",
                           "benchmark_return_pct": spy, "difference_vs_spy_pp": ret - spy,
                           "weight_per_stock_pct": 100 / 3})
    with STRATEGIES.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(strategies[0])); w.writeheader(); w.writerows(strategies)
    ordered = sorted(rows, key=lambda r: r["overall_score"], reverse=True)
    lines = ["# July 2024 full-factor pilot comparison", "",
             "**Snapshot:** July 1, 2024; market-cap price date July 3, 2024.",
             "**Forward period:** July 3, 2024 through July 1, 2024.",
             "**Universe:** WMT, TGT, HD, LOW, COST and AZO. **Benchmark:** SPY.", "",
             "## Overall scores and returns", "",
             "| Rank | Ticker | Risk | Valuation | Quality | Overall | Adjusted return |",
             "|---:|---|---:|---:|---:|---:|---:|"]
    for i, r in enumerate(ordered, 1):
        lines.append(f'| {i} | {r["ticker"]} | {r["risk_score"]:.2f} | {r["valuation_score"]:.2f} | {r["quality_score"]:.2f} | {r["overall_score"]:.2f} | {r["forward_return_pct"]:+.4f}% |')
    lines += ["", "## Strategy comparison", "", "| Strategy | Top three | Equal-weight return | Difference vs SPY |",
              "|---|---|---:|---:|"]
    for s in strategies:
        lines.append(f'| {s["strategy"]} | {s["selected_tickers"].replace(";", ", ")} | {s["portfolio_return_pct"]:+.4f}% | {s["difference_vs_spy_pp"]:+.4f} pp |')
    lines += ["", f"SPY adjusted total return: **{spy:+.4f}%**.", "",
              "## Method and limitations", "",
              "Percentile ranks are relative only to these six names, with average ranks for ties. Higher is better except STA and SNOA. Risk weights: NWC/TA 10%, STA 15%, SNOA 15%, CFOA 25%, Altman Z 35%; Valuation: BM 50%, EY 50%; Quality: ROC 40%, MS 30%, MG 30%. Overall is the equal-weight average of the three groups.",
              "",
              "CFOA is four annual FCF observations divided by snapshot total assets. MS is mean gross margin divided by sample standard deviation. MG is annualized geometric change from the oldest to newest of four gross-margin observations. Ordinary debt is used for SNOA and EV; finance lease obligations are excluded to match the 2025 pilot. EBIT is filing-reported operating income (AutoZone reported operating profit) as a proxy, not certified Yahoo EBIT parity. Returns use adjusted-close ratios, which include splits and dividends.",
              "",
              "This is a six-stock exploratory demonstration, not a validated or predictive backtest. The current-universe sample creates survivorship bias; ranks are not full-category peer ranks; Costco's gross-margin convention includes membership fees; inputs include provisional mappings; no transaction costs, slippage or taxes are included; Yahoo data may be revised. Top-three equal weighting is a demonstration rule, not investment advice.", ""]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    return rows, strategies

if __name__ == "__main__":
    rows, strategies = write_artifacts()
    for row in sorted(rows, key=lambda r: r["overall_score"], reverse=True):
        print(f'{row["ticker"]}: overall {row["overall_score"]:.2f}; return {row["forward_return_pct"]:+.4f}%')
    print("Strategies:", strategies)
