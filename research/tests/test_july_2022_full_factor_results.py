import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class July2022FullFactorResultsTests(unittest.TestCase):
    def test_six_companies_and_snapshot_date(self):
        rows = read_csv("PILOT_2022_FULL_FACTOR_RESULTS.csv")
        self.assertEqual({r["ticker"] for r in rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        self.assertEqual(len(rows), 6)
        self.assertTrue(all(r["snapshot_date"] == "2022-07-01" for r in rows))
        self.assertTrue(all(r["return_end_date"] == "2023-07-03" for r in rows))

    def test_forward_returns_match_price_endpoint_register(self):
        rows = {r["ticker"]: r for r in read_csv("PILOT_2022_FULL_FACTOR_RESULTS.csv")}
        prices = {r["ticker"]: r for r in read_csv("PILOT_2022_PRICE_ENDPOINTS_SIX_STOCKS_SPY.csv")}
        self.assertEqual(set(prices), set(rows) | {"SPY"})
        for ticker, row in rows.items():
            self.assertAlmostEqual(
                float(row["forward_return_pct"]),
                float(prices[ticker]["total_return_pct"]),
                places=8,
            )
        self.assertAlmostEqual(float(prices["SPY"]["total_return_pct"]), 18.3078923952, places=8)

    def test_strategy_membership_and_return_arithmetic(self):
        rows = read_csv("PILOT_2022_STRATEGY_COMPARISON.csv")
        expected = {
            "Risk": {"TGT", "WMT", "HD"},
            "Valuation": {"AZO", "COST", "LOW"},
            "Quality": {"COST", "WMT", "HD"},
            "Overall": {"AZO", "COST", "HD"},
        }
        self.assertEqual({r["strategy"] for r in rows}, set(expected))
        for strategy, members in expected.items():
            selected = [r for r in rows if r["strategy"] == strategy]
            self.assertEqual({r["ticker"] for r in selected}, members)
            self.assertEqual(len(selected), 3)
            self.assertTrue(all(abs(float(r["equal_weight_pct"]) - 100/3) < 1e-8 for r in selected))
            calculated = sum(float(r["forward_return_pct"]) for r in selected) / 3
            for row in selected:
                self.assertAlmostEqual(float(row["strategy_portfolio_return_pct"]), calculated, places=8)
                self.assertAlmostEqual(
                    float(row["difference_vs_spy_pp"]),
                    calculated - float(row["spy_return_pct"]),
                    places=8,
                )

    def test_snapshot_price_and_market_cap_fields_are_populated(self):
        files = [
            "PILOT_2022_WMT_SNAPSHOT_INPUTS.csv",
            "PILOT_2022_TGT_HD_SNAPSHOT_INPUTS.csv",
            "PILOT_2022_LOW_SNAPSHOT_INPUTS.csv",
            "PILOT_2022_COST_SNAPSHOT_INPUTS.csv",
            "PILOT_2022_AZO_SNAPSHOT_INPUTS.csv",
        ]
        rows = []
        for name in files:
            rows.extend(read_csv(name))
        self.assertEqual({r["ticker"] for r in rows}, {"WMT", "TGT", "HD", "LOW", "COST", "AZO"})
        for row in rows:
            self.assertEqual(row["price_date"], "2022-07-01")
            self.assertGreater(float(row["close_usd"]), 0)
            self.assertGreater(float(row["market_cap_usd_millions"]), 0)


if __name__ == "__main__":
    unittest.main()
