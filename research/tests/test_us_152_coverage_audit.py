import gzip
import json
import unittest
from datetime import date, datetime, timezone
from unittest.mock import patch

from research.us_152_coverage_audit import (decode_json_response, eligible_filing, fact_coverage, filings_from_blocks, next_session, ticker_map, universe, price_ticker_for_date, LISTING_START, PRICE_TICKER_HISTORY, adjusted_total_return_pct, yahoo_prices)


class US152CoverageAuditTests(unittest.TestCase):
    def test_json_response_decoder_handles_gzip(self):
        expected = {"message": "SEC response"}
        compressed = gzip.compress(json.dumps(expected).encode("utf-8"))
        self.assertEqual(decode_json_response(compressed), expected)

    def test_json_response_decoder_handles_plain_json(self):
        raw = b'{"message": "plain response"}'
        self.assertEqual(decode_json_response(raw), {"message": "plain response"})

    def test_universe_contains_152_unique_additional_us_tickers(self):
        rows = universe()
        tickers = {row['ticker'] for row in rows}
        self.assertEqual(len(rows), 152)
        self.assertEqual(len(tickers), 152)
        self.assertFalse(tickers.intersection({'WMT', 'TGT', 'HD', 'LOW', 'COST', 'AZO'}))

    def test_sec_ticker_map_preserves_ambiguous_matches(self):
        payload = {'fields': ['cik', 'name', 'ticker', 'exchange'],
                   'data': [[123, 'Issuer A', 'AAA', 'NYSE'], [456, 'Issuer B', 'AAA', 'NASDAQ']]}
        mapped = ticker_map(payload)
        self.assertEqual(len(mapped['AAA']), 2)
        self.assertEqual(mapped['AAA'][0]['cik'], '0000000123')

    def test_filing_history_parser_combines_recent_and_older_blocks(self):
        recent = {'form': ['10-K'], 'filingDate': ['2023-05-01'],
                  'reportDate': ['2023-03-31'], 'accessionNumber': ['recent'],
                  'primaryDocument': ['recent.htm']}
        older = {'form': ['10-K'], 'filingDate': ['2022-02-24'],
                 'reportDate': ['2021-12-31'], 'accessionNumber': ['older'],
                 'primaryDocument': ['older.htm']}
        rows = filings_from_blocks([recent, older])
        self.assertEqual({row['accession'] for row in rows}, {'recent', 'older'})

    def test_parser_recognizes_foreign_and_regulation_a_annual_forms(self):
        block = {'form': ['20-F', '40-F', '1-K'], 'filingDate': ['2023-03-01', '2023-03-02', '2023-03-03'],
                 'reportDate': ['2022-12-31', '2022-12-31', '2022-12-31'],
                 'accessionNumber': ['20f', '40f', '1k'],
                 'primaryDocument': ['20f.htm', '40f.htm', '1k.htm']}
        rows = filings_from_blocks([block])
        self.assertEqual({row['form'] for row in rows}, {'20-F', '40-F', '1-K'})

    def test_eligible_filing_accepts_20f_and_1k(self):
        rows = [
            {'form': '20-F', 'filed': '2023-03-01', 'report_end': '2022-12-31', 'accession': 'foreign'},
            {'form': '1-K', 'filed': '2023-04-01', 'report_end': '2022-12-31', 'accession': 'reg-a'},
        ]
        self.assertEqual(eligible_filing(rows, date(2023, 7, 1))['accession'], 'reg-a')

    def test_ifrs_fact_coverage_tracks_currency_and_20f_facts(self):
        payload = {'facts': {'ifrs-full': {
            'Revenue': {'units': {'EUR': [
                {'form': '20-F', 'filed': '2023-03-01', 'start': '2022-01-01', 'end': '2022-12-31', 'val': 1000},
            ]}},
            'CurrentAssets': {'units': {'EUR': [
                {'form': '20-F', 'filed': '2023-03-01', 'end': '2022-12-31', 'val': 500},
            ]}},
        }}}
        coverage = fact_coverage(payload, date(2023, 7, 1))
        self.assertTrue(coverage['revenue']['present'])
        self.assertTrue(coverage['current_assets']['present'])
        self.assertEqual(coverage['revenue']['units'], ['EUR'])

    def test_giftify_current_symbol_is_tried_before_historical_alias(self):
        history = PRICE_TICKER_HISTORY['GIFT']
        self.assertEqual(history[0], ('GIFT', date.min, date.max))
        self.assertEqual(history[1], ('RSTN', date.min, date(2024, 10, 27)))
        # Keep the first (current-symbol) observation when both symbols overlap.
        price_data = {'date_symbols': {
            date(2022, 7, 5): 'GIFT',
            date(2024, 9, 30): 'GIFT',
            date(2024, 10, 28): 'GIFT',
        }}
        self.assertEqual(price_ticker_for_date('GIFT', date(2022, 7, 5), price_data), 'GIFT')
        self.assertEqual(price_ticker_for_date('GIFT', date(2024, 9, 30), price_data), 'GIFT')
        self.assertEqual(price_ticker_for_date('GIFT', date(2024, 10, 28), price_data), 'GIFT')

    def test_historical_alias_is_fallback_for_uncovered_dates(self):
        # The date map can identify RSTN when the current symbol did not return it.
        price_data = {'date_symbols': {date(2022, 7, 5): 'RSTN'}}
        self.assertEqual(price_ticker_for_date('GIFT', date(2022, 7, 5), price_data), 'RSTN')
        self.assertEqual(LISTING_START['MSS'][0], date(2023, 10, 5))
        self.assertEqual(LISTING_START['SN'][0], date(2023, 7, 31))

    def test_eligible_filing_uses_latest_filing_available_at_snapshot(self):
        rows = [
            {'form': '10-K', 'filed': '2022-03-01', 'report_end': '2021-12-31', 'accession': 'old'},
            {'form': '10-K', 'filed': '2022-08-01', 'report_end': '2022-06-30', 'accession': 'future'},
            {'form': '10-K/A', 'filed': '2022-06-20', 'report_end': '2021-12-31', 'accession': 'amended'},
        ]
        selected = eligible_filing(rows, date(2022, 7, 1))
        self.assertEqual(selected['accession'], 'amended')

    def test_fact_coverage_respects_filing_and_period_cutoff(self):
        payload = {'facts': {'us-gaap': {
            'Assets': {'units': {'USD': [
                {'form': '10-K', 'filed': '2022-03-01', 'end': '2022-01-31', 'val': 100},
                {'form': '10-K', 'filed': '2022-08-01', 'end': '2022-07-31', 'val': 200},
            ]}},
            'OperatingIncomeLoss': {'units': {'USD': [
                {'form': '10-K', 'filed': '2022-03-01', 'start': '2021-02-01', 'end': '2022-01-31', 'val': 10},
            ]}},
        }}}
        coverage = fact_coverage(payload, date(2022, 7, 1))
        self.assertTrue(coverage['total_assets']['present'])
        self.assertEqual(coverage['total_assets']['periods'], 1)
        self.assertTrue(coverage['operating_income']['present'])

    def test_yahoo_prices_preserves_adjusted_close_by_iso_date(self):
        stamp = int(datetime(2022, 7, 1, tzinfo=timezone.utc).timestamp())
        payload = {"chart": {"result": [{
            "timestamp": [stamp],
            "indicators": {
                "adjclose": [{"adjclose": [10.5]}],
                "quote": [{"close": [10.0]}],
            },
        }]}}
        with patch("research.us_152_coverage_audit.get_json", return_value=payload):
            result = yahoo_prices("TEST", "Test User test@example.com")
        self.assertEqual(result["prices"]["2022-07-01"]["adjusted_close"], 10.5)
        self.assertEqual(result["date_symbols"][date(2022, 7, 1)], "TEST")

    def test_adjusted_total_return_uses_endpoint_ratio(self):
        self.assertAlmostEqual(adjusted_total_return_pct(100.0, 125.0), 25.0)
        self.assertAlmostEqual(adjusted_total_return_pct(100.0, 80.0), -20.0)

    def test_adjusted_total_return_rejects_missing_or_nonpositive_prices(self):
        self.assertIsNone(adjusted_total_return_pct(None, 100.0))
        self.assertIsNone(adjusted_total_return_pct(100.0, None))
        self.assertIsNone(adjusted_total_return_pct(0.0, 100.0))
        self.assertIsNone(adjusted_total_return_pct(100.0, -1.0))

    def test_price_session_picker_uses_first_session_on_or_after_date(self):
        dates = [date(2022, 7, 5), date(2022, 7, 6)]
        self.assertEqual(next_session(dates, date(2022, 7, 4)), date(2022, 7, 5))
        self.assertIsNone(next_session(dates, date(2022, 7, 7)))


if __name__ == '__main__':
    unittest.main()
