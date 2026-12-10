from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def _validate_history(ticker: str) -> None:
    frame = pd.read_csv(ROOT / f"PILOT_2023_{ticker}_ANNUAL_INPUTS.csv")
    assert frame["ticker"].tolist() == [ticker] * 4
    assert frame["fiscal_year"].tolist() == [2022, 2021, 2020, 2019]
    assert frame["period_end"].notna().all()
    assert frame["source_10k_filing_date"].notna().all()
    assert frame["source_10k_url"].str.startswith("https://www.sec.gov/").all()
    assert (frame["total_revenue_usd_millions"] > 0).all()
    assert (frame["cost_of_revenue_usd_millions"] > 0).all()
    assert (frame["free_cash_flow_usd_millions"] - (
        frame["operating_cash_flow_usd_millions"] - frame["capital_expenditures_usd_millions"]
    )).abs().max() < 1e-6
    expected_margin = (
        frame["yahoo_equivalent_gross_profit_usd_millions"]
        / frame["total_revenue_usd_millions"]
    )
    assert (frame["gross_margin"] - expected_margin).abs().max() < 1e-9


def test_costco_2023_annual_history():
    _validate_history("COST")


def test_autozone_2023_annual_history():
    _validate_history("AZO")
