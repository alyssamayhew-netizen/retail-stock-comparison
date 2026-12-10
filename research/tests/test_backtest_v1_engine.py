import unittest

import pandas as pd

from research.backtest_v1_engine import BacktestConfig, run_annual_backtest


class BacktestV1EngineTests(unittest.TestCase):
    def test_point_in_time_cutoff_and_equal_weight_returns(self):
        scores = pd.DataFrame([
            {"ticker": "AAA", "available_date": "2009-12-31",
             "overall_score": 2, "risk_score": 2, "valuation_score": 2, "quality_score": 2},
            {"ticker": "BBB", "available_date": "2010-01-02",
             "overall_score": 99, "risk_score": 99, "valuation_score": 99, "quality_score": 99},
        ])
        prices = pd.DataFrame([
            {"date": "2010-01-02", "ticker": "AAA", "adjusted_close": 100},
            {"date": "2010-12-31", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2010-01-02", "ticker": "BBB", "adjusted_close": 100},
            {"date": "2010-12-31", "ticker": "BBB", "adjusted_close": 200},
            {"date": "2011-01-03", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2011-12-30", "ticker": "AAA", "adjusted_close": 121},
            {"date": "2011-01-03", "ticker": "BBB", "adjusted_close": 200},
            {"date": "2011-12-30", "ticker": "BBB", "adjusted_close": 220},
        ])
        benchmark = pd.DataFrame([
            {"date": "2010-01-02", "adjusted_close": 100},
            {"date": "2010-12-31", "adjusted_close": 105},
            {"date": "2011-01-03", "adjusted_close": 105},
            {"date": "2011-12-30", "adjusted_close": 110},
        ])
        result = run_annual_backtest(
            scores, prices, benchmark,
            BacktestConfig(top_n=1, first_rebalance="2010-01-01", last_rebalance="2011-01-01")
        )
        # BBB's excellent score was not public by the 2010 rebalance date.
        self.assertAlmostEqual(result["annual_results"].iloc[0]["Overall"], 0.10)
        self.assertEqual(result["annual_results"].iloc[0]["overall_holdings_used"], 1)

    def test_july_snapshot_uses_next_twelve_month_period(self):
        scores = pd.DataFrame([
            {"ticker": "AAA", "available_date": "2020-06-30",
             "overall_score": 2, "risk_score": 2, "valuation_score": 2, "quality_score": 2},
            {"ticker": "BBB", "available_date": "2020-07-02",
             "overall_score": 99, "risk_score": 99, "valuation_score": 99, "quality_score": 99},
        ])
        prices = pd.DataFrame([
            {"date": "2020-07-02", "ticker": "AAA", "adjusted_close": 100},
            {"date": "2021-06-30", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2021-07-02", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2022-06-30", "ticker": "AAA", "adjusted_close": 121},
        ])
        benchmark = pd.DataFrame([
            {"date": "2020-07-02", "adjusted_close": 100},
            {"date": "2021-06-30", "adjusted_close": 105},
            {"date": "2021-07-02", "adjusted_close": 105},
            {"date": "2022-06-30", "adjusted_close": 110},
        ])
        result = run_annual_backtest(
            scores, prices, benchmark,
            BacktestConfig(top_n=1, first_rebalance="2020-07-01", last_rebalance="2021-07-01")
        )
        first = result["annual_results"].iloc[0]
        self.assertEqual(first["period_start"], "2020-07-01")
        self.assertEqual(first["period_end"], "2021-07-01")
        # BBB's score arrived after the July 1 snapshot and cannot be selected.
        self.assertAlmostEqual(first["Overall"], 0.10)

    def test_missing_selected_holding_withholds_period_return(self):
        scores = pd.DataFrame([
            {"ticker": "AAA", "available_date": "2009-12-31",
             "overall_score": 2, "risk_score": 2, "valuation_score": 2, "quality_score": 2},
            {"ticker": "BBB", "available_date": "2009-12-31",
             "overall_score": 1, "risk_score": 1, "valuation_score": 1, "quality_score": 1},
        ])
        prices = pd.DataFrame([
            {"date": "2010-01-04", "ticker": "AAA", "adjusted_close": 100},
            {"date": "2010-12-31", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2011-01-03", "ticker": "AAA", "adjusted_close": 110},
            {"date": "2011-12-30", "ticker": "AAA", "adjusted_close": 121},
        ])
        benchmark = pd.DataFrame([
            {"date": "2010-01-04", "adjusted_close": 100},
            {"date": "2010-12-31", "adjusted_close": 105},
            {"date": "2011-01-03", "adjusted_close": 105},
            {"date": "2011-12-30", "adjusted_close": 110},
        ])
        result = run_annual_backtest(
            scores, prices, benchmark,
            BacktestConfig(top_n=2, first_rebalance="2010-01-01", last_rebalance="2011-01-01")
        )
        first = result["annual_results"].iloc[0]
        self.assertEqual(first["overall_holdings_selected"], 2)
        self.assertEqual(first["overall_holdings_used"], 1)
        self.assertTrue(pd.isna(first["Overall"]))
        self.assertIsNone(result["summary"]["Overall"]["cagr"])
        self.assertEqual(result["summary"]["Overall"]["missing_periods"], 1)

    def test_first_year_loss_counts_against_initial_capital(self):
        from research.backtest_v1_engine import _metrics

        result = _metrics([-0.25, 0.10])
        self.assertAlmostEqual(result["max_drawdown_annual_checkpoints"], -0.25)
        self.assertEqual(result["periods"], 2)

    def test_duplicate_price_rows_are_rejected(self):
        scores = pd.DataFrame(columns=[
            "ticker", "available_date", "overall_score", "risk_score",
            "valuation_score", "quality_score"
        ])
        prices = pd.DataFrame([
            {"date": "2010-01-02", "ticker": "AAA", "adjusted_close": 10},
            {"date": "2010-01-02", "ticker": "AAA", "adjusted_close": 10},
        ])
        benchmark = pd.DataFrame([
            {"date": "2010-01-02", "adjusted_close": 10},
            {"date": "2011-01-02", "adjusted_close": 11},
        ])
        with self.assertRaises(ValueError):
            run_annual_backtest(scores, prices, benchmark)


if __name__ == "__main__":
    unittest.main()
