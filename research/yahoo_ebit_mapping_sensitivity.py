"""Compare current mixed filing EBIT proxies with a consistent operating-income sensitivity."""
import csv
from pathlib import Path

from full_factor_pilot import (
    TICKERS, RISK_WEIGHTS, VALUATION_WEIGHTS, QUALITY_WEIGHTS,
    LOWER_IS_BETTER, percentile_ranks, calculate_from_sources,
)

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "PILOT_2025_EBIT_MAPPING_SENSITIVITY_INPUTS.csv"
RESULTS = ROOT / "PILOT_2025_EBIT_MAPPING_SENSITIVITY_RESULTS.csv"
SUMMARY = ROOT / "PILOT_2025_EBIT_MAPPING_SENSITIVITY.md"


def read_index(path):
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    indexed = {row["ticker"]: row for row in rows}
    if len(indexed) != len(rows) or set(indexed) != TICKERS:
        raise ValueError(f"{path.name}: expected exactly six unique pilot tickers")
    return indexed


def strategy_summary(rows, spy_return):
    strategies = {}
    for label, score_key in (
        ("Risk", "risk_score"), ("Valuation", "valuation_score"),
        ("Quality", "quality_score"), ("Overall", "overall_score"),
    ):
        picks = sorted(rows, key=lambda r: (-r[score_key], r["ticker"]))[:3]
        result = sum(r["forward_return_pct"] for r in picks) / 3
        strategies[label] = {
            "tickers": [r["ticker"] for r in picks],
            "return_pct": result,
            "difference_vs_spy_pp": result - spy_return,
        }
    return strategies


def calculate(data_dir=ROOT):
    base_ranked, base_summary = calculate_from_sources(data_dir)
    eyroc = read_index(Path(data_dir) / "PILOT_2025_EY_ROC_PROXY_RESULTS.csv")
    altman_inputs = read_index(Path(data_dir) / "PILOT_2025_ALTMAN_Z_INPUTS.csv")
    altman_results = read_index(Path(data_dir) / "PILOT_2025_ALTMAN_Z_RESULTS.csv")
    mapping = read_index(Path(data_dir) / INPUT.name)
    base = {row["ticker"]: dict(row) for row in base_ranked}

    # Retain source order only for deterministic output; score ties break alphabetically.
    sensitivity = []
    for ticker in sorted(TICKERS):
        row = base[ticker]
        e = eyroc[ticker]
        z = altman_inputs[ticker]
        z_result = altman_results[ticker]
        m = mapping[ticker]
        candidate_ebit = float(m["operating_income_candidate_usd_millions"])
        ev = float(e["enterprise_value_usd_millions"])
        roc_capital = float(e["net_ppe_usd_millions"]) + float(e["net_working_capital_usd_millions"])
        assets = float(z["total_assets_usd_millions"])
        candidate_ey = candidate_ebit / ev
        candidate_roc = candidate_ebit / roc_capital
        candidate_z = (
            0.012 * float(z["working_capital_usd_millions"]) / assets
            + 0.014 * float(z["retained_earnings_usd_millions"]) / assets
            + 0.033 * candidate_ebit / assets
            + 0.006 * float(z["market_cap_usd_millions"]) / float(z["total_liabilities_usd_millions"])
            + 0.999 * float(z["sales_usd_millions"]) / assets
        )
        sensitivity.append({
            **row,
            "current_pilot_ey": float(e["earnings_yield"]),
            "operating_income_ey": candidate_ey,
            "current_pilot_roc": float(e["roc"]),
            "operating_income_roc": candidate_roc,
            "current_pilot_altman_z": float(z_result["altman_z"]),
            "operating_income_altman_z": candidate_z,
            "operating_income_ebit_usd_millions": candidate_ebit,
            "ebit_mapping_note": m["source_note"],
        })

    # Re-rank all factor values under the consistent operating-income case.
    for metric in list(RISK_WEIGHTS) + list(VALUATION_WEIGHTS) + list(QUALITY_WEIGHTS):
        source_key = {
            "ey": "operating_income_ey",
            "roc": "operating_income_roc",
            "altman_z": "operating_income_altman_z",
        }.get(metric)
        values = [r[source_key] if source_key else r[metric] for r in sensitivity]
        ranks = percentile_ranks(values, lower_is_better=metric in LOWER_IS_BETTER)
        for row, value, rank in zip(sensitivity, values, ranks):
            if source_key:
                row[metric] = value
            row[f"{metric}_percentile"] = rank

    for row in sensitivity:
        row["risk_score"] = sum(row[f"{m}_percentile"] * w for m, w in RISK_WEIGHTS.items())
        row["valuation_score"] = sum(row[f"{m}_percentile"] * w for m, w in VALUATION_WEIGHTS.items())
        row["quality_score"] = sum(row[f"{m}_percentile"] * w for m, w in QUALITY_WEIGHTS.items())
        row["overall_score"] = (row["risk_score"] + row["valuation_score"] + row["quality_score"]) / 3

    sensitivity.sort(key=lambda r: (-r["overall_score"], r["ticker"]))
    spy = base_summary["benchmark_return_pct"]
    base_strategies = strategy_summary(list(base.values()), spy)
    sensitivity_strategies = strategy_summary(sensitivity, spy)
    summary = {
        "spy_return_pct": spy,
        "base_strategies": base_strategies,
        "operating_income_strategies": sensitivity_strategies,
        "base_overall_order": [r["ticker"] for r in base_ranked],
        "operating_income_overall_order": [r["ticker"] for r in sensitivity],
    }
    return sensitivity, summary


def write_artifacts(data_dir=ROOT):
    rows, summary = calculate(data_dir)
    fields = [
        "ticker", "current_pilot_ey", "operating_income_ey",
        "current_pilot_roc", "operating_income_roc",
        "current_pilot_altman_z", "operating_income_altman_z",
        "operating_income_ebit_usd_millions", "ebit_mapping_note",
        "risk_score", "valuation_score", "quality_score", "overall_score",
        "forward_return_pct",
    ]
    with (Path(data_dir) / RESULTS.name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# EBIT mapping sensitivity — July 1, 2025 pilot",
        "",
        "## Purpose",
        "",
        "The recovered original financial_analysis.py reads the latest non-null annual income-statement row named `EBIT` for Earnings Yield, ROC and Altman Z. The original source does not itself establish how Yahoo populated that row in July 2025. This sensitivity applies one consistent filing-reported operating-income/profit candidate to all six companies, while keeping the current mixed filing proxies as the comparison case.",
        "",
        "This is a sensitivity analysis, not proof that operating income exactly reproduces Yahoo's historical EBIT row.",
        "",
        "## Factor values: current proxy vs operating-income sensitivity",
        "",
        "| Ticker | Current EY | Operating-income EY | Current ROC | Operating-income ROC | Current Z | Operating-income Z |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in sorted(rows, key=lambda x: x["ticker"]):
        lines.append(
            f'| {r["ticker"]} | {r["current_pilot_ey"]:.4%} | {r["operating_income_ey"]:.4%} | '
            f'{r["current_pilot_roc"]:.4%} | {r["operating_income_roc"]:.4%} | '
            f'{r["current_pilot_altman_z"]:.4f} | {r["operating_income_altman_z"]:.4f} |'
        )
    lines.extend([
        "",
        "## Strategy comparison",
        "",
        f'SPY adjusted return: **{summary["spy_return_pct"]:+.4f}%**.',
        "",
        "| Strategy | Current proxy top three | Current return | Operating-income top three | Operating-income return |",
        "|---|---|---:|---|---:|",
    ])
    for name in ("Risk", "Valuation", "Quality", "Overall"):
        b = summary["base_strategies"][name]
        s = summary["operating_income_strategies"][name]
        lines.append(
            f'| {name} | {", ".join(b["tickers"])} | {b["return_pct"]:+.4f}% | '
            f'{", ".join(s["tickers"])} | {s["return_pct"]:+.4f}% |'
        )
    lines.extend([
        "",
        f'Current Overall order: {", ".join(summary["base_overall_order"])}.',
        f'Operating-income Overall order: {", ".join(summary["operating_income_overall_order"])}.',
        "",
        "## Interpretation and limitations",
        "",
        "- The original source confirms the field key `EBIT`, not a direct request for the `Operating Income` row.",
        "- Legacy yfinance field documentation maps `ebit` to Yahoo's `Operating Income or Loss` line. Yahoo's newer dataset has changed EBIT methodology, including interest net of interest earned; the new methodology also recalculates some past-period figures.",
        "- The six-company operating-income sensitivity is therefore a consistent candidate scenario, not an authenticated 2025 Yahoo data snapshot.",
        "- Market capitalization, enterprise value, ROC capital denominator, all non-EBIT factors and forward returns are held constant between scenarios.",
        "- Percentiles remain relative to only these six pilot stocks; the sample has current-universe/survivorship bias and is not statistically meaningful.",
        "",
        "Sources: original saved app module `Pasted text(2).txt`; legacy yfinance field mapping https://github.com/Ljupch0/yfinance/blob/master/README.Rmd; Yahoo methodology notice https://help.yahoo.com/kb/finance-for-web/financial-statements-yahoo-finance-changing-sln37694.html.",
        "",
    ])
    (Path(data_dir) / SUMMARY.name).write_text("\n".join(lines), encoding="utf-8")
    return rows, summary


if __name__ == "__main__":
    rows, summary = write_artifacts()
    for name in ("Risk", "Valuation", "Quality", "Overall"):
        b, s = summary["base_strategies"][name], summary["operating_income_strategies"][name]
        print(f'{name}: {b["tickers"]} {b["return_pct"]:+.4f}% -> {s["tickers"]} {s["return_pct"]:+.4f}%')
