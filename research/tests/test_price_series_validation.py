import unittest
from datetime import date

import pandas as pd

from research.price_series_validation import (
    calculate_adjusted_return,
    normalize_history,
)


class PriceSeriesValidationTests(unittest.TestCase):
    def setUp(self):
        self.history = pd.DataFrame(
            {
                "Close": [100.0, 110.0, 120.0],
                "Adj Close": [98.0, 107.8, 114.66],
                "Dividends": [0.0, 1.0, 0.0],
                "Stock Splits": [0.0, 0.0, 0.0],
            },
            index=pd.to_datetime(["2025-07-01", "2025-07-02", "2026-07-01"]),
        )

    def test_uses_adjusted_close_not_raw_close(self):
        result = calculate_adjusted_return(self.history, "TEST")
        self.assertAlmostEqual(result.return_fraction, 114.66 / 98.0 - 1.0)
        self.assertNotAlmostEqual(result.return_fraction, 120.0 / 100.0 - 1.0)
        self.assertEqual(result.start.observed_date, date(2025, 7, 1))
        self.assertEqual(result.end.observed_date, date(2026, 7, 1))
        self.assertEqual(result.start.close, 100.0)
        self.assertEqual(result.end.close, 120.0)
        self.assertEqual(result.start.adjusted_close, 98.0)

    def test_next_trading_session_is_selected_for_holiday(self):
        history = self.history.drop(pd.Timestamp("2025-07-01"))
        result = calculate_adjusted_return(history, "TEST")
        self.assertEqual(result.start.observed_date, date(2025, 7, 2))

    def test_refuses_raw_close_fallback(self):
        with self.assertRaisesRegex(ValueError, "Raw Close is not an acceptable substitute"):
            normalize_history(self.history.drop(columns=["Adj Close"]))

    def test_rejects_duplicate_dates(self):
        duplicate = pd.concat([self.history, self.history.iloc[[0]]])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            normalize_history(duplicate)

    def test_rejects_invalid_date_order(self):
        with self.assertRaisesRegex(ValueError, "End date"):
            calculate_adjusted_return(self.history, "TEST", date(2026, 7, 1), date(2025, 7, 1))


if __name__ == "__main__":
    unittest.main()
