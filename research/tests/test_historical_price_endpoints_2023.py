import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import historical_price_endpoints_2023 as prices


class HistoricalPriceEndpoint2023Tests(unittest.TestCase):
    def test_snapshot_and_anniversary_use_first_trading_sessions(self):
        self.assertEqual(prices.START_DATE, "2023-07-03")
        self.assertEqual(prices.END_DATE, "2024-07-01")

    def test_expected_six_stocks_and_spy(self):
        self.assertEqual(set(prices.TICKERS), {"WMT", "TGT", "HD", "LOW", "COST", "AZO", "SPY"})

    def test_adjusted_close_return(self):
        self.assertAlmostEqual(prices.endpoint_return(100, 112), 0.12)

    def test_rejects_nonpositive_adjusted_closes(self):
        for start, end in ((0, 100), (100, 0), (-1, 100), (100, -1)):
            with self.subTest(start=start, end=end):
                with self.assertRaises(ValueError):
                    prices.endpoint_return(start, end)


if __name__ == "__main__":
    unittest.main()
