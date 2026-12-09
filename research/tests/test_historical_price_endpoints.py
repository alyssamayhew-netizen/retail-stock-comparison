import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from historical_price_endpoints import endpoint_return


class HistoricalPriceEndpointTests(unittest.TestCase):
    def test_adjusted_close_return(self):
        self.assertTrue(math.isclose(endpoint_return(100, 110), 0.10))

    def test_rejects_zero_or_negative_adjusted_closes(self):
        for start, end in ((0, 100), (100, 0), (-1, 100), (100, -1)):
            with self.subTest(start=start, end=end):
                with self.assertRaises(ValueError):
                    endpoint_return(start, end)


if __name__ == "__main__":
    unittest.main()
