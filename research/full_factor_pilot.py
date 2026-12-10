"""Exploratory six-company full-factor strategy comparison for the July 1, 2025 snapshot."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SNAPSHOT = "2025-07-01"
END_DATE = "2026-07-01"
TICKERS = {"WMT", "TGT", "HD", "LOW", "COST", "AZO"}
RISK_WEIGHTS = {"nwc_to_assets": 0.10, "sta": 0.15, "snoa": 0.15, "cfoa": 0.25, "altman_z": 0.35}
VALUATION_WEIGHTS = {"bm": 0.50, "ey": 0.50}
QUALITY_WEIGHTS = {"roc": 0.40, "ms": 0.30, "mg": 0.30}
LOWER_IS_BETTER = {"sta", "snoa"}


def index_rows(rows, label):
    indexed = {}
    for row in rows:
        ticker = row["ticker"]
        if ticker in indexed:
            raise ValueError(f"{label}: duplicate ticker {ticker}")
        indexed[ticker] = row
    if set(indexed) != TICKERS:
        raise ValueError(f"{label}: expected {sorted(TICKERS)}, found {sorted(indexed)}")
    return indexed


def percentile_ranks(values, lower_is_better=False):
    """Pandas-compatible average percentile ranks; best observation receives 100."""
    ordered = sorted(values, reverse=lower_is_better)
    n = len(ordered)
    rank_by_value = {}
    for value in set(values):
        positions = [i + 1 for i, candidate in enumerate(ordered) if candidate == value]
        rank_by_value[value] = (sum(positions) / len(positions)) / n * 100
    return [rank_by_value[value] for value in values]


def calculate_from_sources(data_dir=ROOT):
    def read(name):
        with (Path(data_dir) / name).open(newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    sec = index_rows(read("SEC_PILOT_2025_VERIFIED_INPUTS.csv"), "SEC inputs")
    snoa = index_rows(read("PILOT_2025_SNOA_RESULTS.csv"), "SNOA results")
    cfoa = index_rows(read("PILOT_2025_CFOA_RESULTS.csv"), "CFOA results")
    altman = index_rows(read("PILOT_2025_ALTMAN_Z_RESULTS.csv"), "Altman Z results")
    bm = index_rows(read("PILOT_2025_BM_RESULTS.csv"), "BM results")
    eyroc = index_rows(read("PILOT_2025_EY_ROC_PROXY_RESULTS.csv"), "EY/ROC results")
    msmg = index_rows(read("PILOT_2025_MS_MG_RESULTS.csv"), "MS/MG results")
    prices_all = read("YAHOO_PRICE_PILOT_2025_2026.csv")
    prices = {row["ticker"]: row for row in prices_all}
    if len(prices) != len(prices_all) or set(prices) != TICKERS | {"SPY"}:
        raise ValueError("Price inputs must contain exactly six pilot stocks plus SPY")

    combined = []
    for ticker in sorted(TICKERS):
        if sec[ticker]["filing_date"] > SNAPSHOT:
            raise ValueError(f"{ticker}: SEC filing is after the snapshot")
        for label, row in (
            ("SNOA", snoa[ticker]), ("CFOA", cfoa[ticker]),
            ("Altman Z", altman[ticker]), ("BM", bm[ticker]),
            ("EY/ROC", eyroc[ticker]), ("MS/MG", msmg[ticker]),
        ):
            if row["snapshot_date"] != SNAPSHOT:
                raise ValueError(f"{ticker}: {label} snapshot date mismatch")
        price = prices[ticker]
        if price["observed_start_date"] != SNAPSHOT or price["observed_end_date"] != END_DATE:
            raise ValueError(f"{ticker}: price endpoints do not match the pilot window")
        combined.append({
            "ticker": ticker,
            "snapshot_date": SNAPSHOT,
            "return_end_date": END_DATE,
            "nwc_to_assets": float(sec[ticker]["nwc_to_assets"]),
            "sta": float(sec[ticker]["sta"]),
            "snoa": float(snoa[ticker]["snoa"]),
            "cfoa": float(cfoa[ticker]["cfoa"]),
            "altman_z": float(altman[ticker]["altman_z"]),
            "bm": float(bm[ticker]["book_to_market"]),
            "ey": float(eyroc[ticker]["earnings_yield"]),
            "roc": float(eyroc[ticker]["roc"]),
            "ms": float(msmg[ticker]["ms"]),
            "mg": float(msmg[ticker]["mg"]),
            "forward_return_pct": float(price["adjusted_return_pct"]),
        })

    metrics = list(RISK_WEIGHTS) + list(VALUATION_WEIGHTS) + list(QUALITY_WEIGHTS)
    for metric in metrics:
        ranks = percentile_ranks(
            [row[metric] for row in combined],
            lower_is_better=metric in LOWER_IS_BETTER,
        )
        for row, rank in zip(combined, ranks):
            row[f"{metric}_percentile"] = rank

    for row in combined:
        row["risk_score"] = sum(row[f"{metric}_percentile"] * weight for metric, weight in RISK_WEIGHTS.items())
        row["valuation_score"] = sum(row[f"{metric}_percentile"] * weight for metric, weight in VALUATION_WEIGHTS.items())
        row["quality_score"] = sum(row[f"{metric}_percentile"] * weight for metric, weight in QUALITY_WEIGHTS.items())
        row["overall_score"] = (row["risk_score"] + row["valuation_score"] + row["quality_score"]) / 3
        row["status"] = "provisional_research_comparison_proxy_inputs"

    ranked = sorted(combined, key=lambda row: (-row["overall_score"], row["ticker"]))
    benchmark = float(prices["SPY"]["adjusted_return_pct"])
    selected = ranked[:3]
    portfolio_return = sum(row["forward_return_pct"] for row in selected) / len(selected)
    category_strategies = {}
    for strategy, score_key in (
        ("Risk", "risk_score"),
        ("Valuation", "valuation_score"),
        ("Quality", "quality_score"),
        ("Overall", "overall_score"),
    ):
        picks = sorted(combined, key=lambda row: (-row[score_key], row["ticker"]))[:3]
        strategy_return = sum(row["forward_return_pct"] for row in picks) / len(picks)
        category_strategies[strategy] = {
            "selected_tickers": [row["ticker"] for row in picks],
            "portfolio_return_pct": strategy_return,
        }
    summary = {
        "selected_tickers": [row["ticker"] for row in selected],
        "portfolio_return_pct": portfolio_return,
        "benchmark_ticker": "SPY",
        "benchmark_return_pct": benchmark,
        "difference_percentage_points": portfolio_return - benchmark,
        "category_strategies": category_strategies,
        "holding_period_start": SNAPSHOT,
        "holding_period_end": END_DATE,
        "portfolio_weighting": "equal_weight_top_three",
    }
    return ranked, summary


def write_artifacts(data_dir=ROOT):
    ranked, summary = calculate_from_sources(data_dir)
    output = Path(data_dir) / "PILOT_2025_FULL_FACTOR_RESULTS.csv"
    fields = [
        "ticker", "snapshot_date", "nwc_to_assets", "nwc_to_assets_percentile",
        "sta", "sta_percentile", "snoa", "snoa_percentile", "cfoa",
        "cfoa_percentile", "altman_z", "altman_z_percentile", "bm",
        "bm_percentile", "ey", "ey_percentile", "roc", "roc_percentile",
        "ms", "ms_percentile", "mg", "mg_percentile", "risk_score",
        "valuation_score", "quality_score", "overall_score",
        "forward_return_pct", "return_end_date", "status",
    ]
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(ranked)

    category_path = Path(data_dir) / "PILOT_2025_CATEGORY_STRATEGY_COMPARISON.csv"
    category_fields = ["strategy", "selection_rank", "ticker", "equal_weight_pct", "forward_return_pct", "strategy_portfolio_return_pct", "spy_return_pct", "difference_vs_spy_pp"]
    with category_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=category_fields)
        writer.writeheader()
        for strategy, details in summary["category_strategies"].items():
            for rank, ticker in enumerate(details["selected_tickers"], 1):
                stock = next(row for row in ranked if row["ticker"] == ticker)
                writer.writerow({
                    "strategy": strategy,
                    "selection_rank": rank,
                    "ticker": ticker,
                    "equal_weight_pct": 100 / 3,
                    "forward_return_pct": stock["forward_return_pct"],
                    "strategy_portfolio_return_pct": details["portfolio_return_pct"],
                    "spy_return_pct": summary["benchmark_return_pct"],
                    "difference_vs_spy_pp": details["portfolio_return_pct"] - summary["benchmark_return_pct"],
                })

    lines = [
        "# Provisional full-factor comparison — July 1, 2025 to July 1, 2026",
        "",
        "## Strategy construction",
        "",
        "This is an exploratory six-stock research comparison, not a validated backtest of the full live app. Each formula is converted to a cross-sectional percentile rank across these six pilot companies. Higher-is-better factors receive higher percentiles; STA and SNOA are ranked lower-is-better. Ties receive average ranks.",
        "",
        "- Risk = NWC/TA 10% + STA 15% + SNOA 15% + CFOA 25% + Altman Z 35%.",
        "- Valuation = BM 50% + Earnings Yield 50%.",
        "- Quality = ROC 40% + MS 30% + MG 30%.",
        "- Overall = equal one-third weights to Risk, Valuation and Quality.",
        "- The top three Overall names are equally weighted for the one-year comparison.",
        "",
        "This six-stock peer set is a pilot simplification. It does not reproduce the app's full category-based peer universe, and it is not a broad retail-sector percentile population.",
        "",
        "## Rankings and forward returns",
        "",
        "| Overall rank | Ticker | Risk | Valuation | Quality | Overall | One-year adjusted return |",
        "|---:|---|---:|---:|---:|---:|---:|",
    ]
    for i, row in enumerate(ranked, 1):
        lines.append(f'| {i} | {row["ticker"]} | {row["risk_score"]:.2f} | {row["valuation_score"]:.2f} | {row["quality_score"]:.2f} | {row["overall_score"]:.2f} | {row["forward_return_pct"]:.4f}% |')
    lines.extend([
        "",
        "## Portfolio comparison",
        "",
        f'- Selected top three: {", ".join(summary["selected_tickers"])}.',
        f'- Equal-weight portfolio return: **{summary["portfolio_return_pct"]:.4f}%**.',
        f'- SPY adjusted return: **{summary["benchmark_return_pct"]:.4f}%**.',
        f'- Difference versus SPY: **{summary["difference_percentage_points"]:.4f} percentage points**.',
        "",
        "## Category-only comparison",
        "",
        "| Strategy | Top three | Equal-weight return | Difference vs SPY |",
        "|---|---|---:|---:|",
        *[f'| {name} | {", ".join(details["selected_tickers"])} | {details["portfolio_return_pct"]:+.4f}% | {details["portfolio_return_pct"] - summary["benchmark_return_pct"]:+.4f} pp |' for name, details in summary["category_strategies"].items()],
        "",
        "The separate category comparison CSV records each selected stock and its equal portfolio weight.",
        "",
        "Returns use Yahoo Finance adjusted-close endpoint ratios, which incorporate splits and dividends; dividends are not added again. The pilot excludes transaction costs, slippage and taxes.",
        "",
        "## Interpretation and limitations",
        "",
        "- This is the first full-formula comparison output, but the inputs are not all provider-parity validated. EY, ROC and Altman Z use filing-derived EBIT mappings; SNOA, CFOA, MS and MG are filing-based reconstructions; BM uses the latest pre-snapshot share-count disclosures and snapshot close.",
        "- The fixed six-company sample is drawn from the current app universe, so survivorship/current-universe bias applies.",
        "- Six observations are far too few to infer predictive power, statistical significance or a robust strategy.",
        "- Percentile ranks are relative only to these six names. The results can change materially with a broader retail peer universe.",
        "- Top-three equal weighting is a demonstration rule, not an optimized or recommended allocation.",
        "- This result must not be presented as proof of investment performance or as a recommendation.",
        "",
        "The calculation is reproducible from the checked-in source CSVs with the full_factor_pilot.py script.",
        "",
    ])
    (Path(data_dir) / "PILOT_2025_FULL_FACTOR_COMPARISON.md").write_text("\n".join(lines), encoding="utf-8")
    return ranked, summary


if __name__ == "__main__":
    ranked, summary = write_artifacts()
    for row in ranked:
        print(f'{row["ticker"]}: overall {row["overall_score"]:.2f}; return {row["forward_return_pct"]:.4f}%')
    print(f'Top-three return: {summary["portfolio_return_pct"]:.4f}% vs SPY {summary["benchmark_return_pct"]:.4f}%')
