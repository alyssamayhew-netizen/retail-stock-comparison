from datetime import date

from research.us_152_coverage_audit import (
    eligible_filing, fact_coverage, next_session, ticker_map, universe,
)


def test_universe_contains_152_unique_additional_us_tickers():
    rows = universe()
    tickers = {row['ticker'] for row in rows}
    assert len(rows) == 152
    assert len(tickers) == 152
    assert not tickers.intersection({'WMT', 'TGT', 'HD', 'LOW', 'COST', 'AZO'})


def test_sec_ticker_map_preserves_ambiguous_matches():
    payload = {
        'fields': ['cik', 'name', 'ticker', 'exchange'],
        'data': [[123, 'Issuer A', 'AAA', 'NYSE'], [456, 'Issuer B', 'AAA', 'NASDAQ']],
    }
    mapped = ticker_map(payload)
    assert len(mapped['AAA']) == 2
    assert mapped['AAA'][0]['cik'] == '0000000123'


def test_eligible_filing_uses_latest_filing_available_at_snapshot():
    rows = [
        {'form': '10-K', 'filed': '2022-03-01', 'report_end': '2021-12-31', 'accession': 'old'},
        {'form': '10-K', 'filed': '2022-08-01', 'report_end': '2022-06-30', 'accession': 'future'},
        {'form': '10-K/A', 'filed': '2022-06-20', 'report_end': '2021-12-31', 'accession': 'amended'},
    ]
    selected = eligible_filing(rows, date(2022, 7, 1))
    assert selected['accession'] == 'amended'


def test_fact_coverage_keeps_filing_date_and_annual_period_cutoff():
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
    assert coverage['total_assets']['present'] is True
    assert coverage['total_assets']['periods'] == 1
    assert coverage['operating_income']['present'] is True


def test_price_session_picker_uses_first_session_after_date():
    dates = [date(2022, 7, 4), date(2022, 7, 5), date(2022, 7, 6)]
    assert next_session(dates, date(2022, 7, 4)) == date(2022, 7, 4)
    assert next_session(dates, date(2022, 7, 7)) is None
