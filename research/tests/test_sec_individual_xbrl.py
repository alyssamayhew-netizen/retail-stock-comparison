import tempfile
import unittest
from pathlib import Path

from research.sec_individual_xbrl import parse_instance, select_asof

XML = '''<?xml version="1.0"?>
<xbrl xmlns="http://www.xbrl.org/2003/instance"
      xmlns:xbrli="http://www.xbrl.org/2003/instance"
      xmlns:xbrldi="http://xbrl.org/2006/xbrldi"
      xmlns:us-gaap="http://fasb.org/us-gaap/2024"
      xmlns:iso4217="http://www.xbrl.org/2003/iso4217">
  <context id="annual"><entity><identifier scheme="http://www.sec.gov/CIK">104169</identifier></entity>
    <period><startDate>2024-02-01</startDate><endDate>2025-01-31</endDate></period></context>
  <context id="quarter"><entity><identifier scheme="http://www.sec.gov/CIK">104169</identifier></entity>
    <period><startDate>2024-11-01</startDate><endDate>2025-01-31</endDate></period></context>
  <context id="instant"><entity><identifier scheme="http://www.sec.gov/CIK">104169</identifier></entity>
    <period><instant>2025-01-31</instant></period></context>
  <context id="segment"><entity><identifier scheme="http://www.sec.gov/CIK">104169</identifier><segment>
    <xbrldi:explicitMember dimension="us-gaap:ProductOrServiceAxis">us-gaap:RetailMember</xbrldi:explicitMember>
    </segment></entity><period><instant>2025-01-31</instant></period></context>
  <unit id="USD"><measure>iso4217:USD</measure></unit>
  <us-gaap:Revenues contextRef="annual" unitRef="USD" decimals="-6">680985000000</us-gaap:Revenues>
  <us-gaap:Revenues contextRef="quarter" unitRef="USD" decimals="-6">171000000000</us-gaap:Revenues>
  <us-gaap:Assets contextRef="instant" unitRef="USD" decimals="-6">260000000000</us-gaap:Assets>
  <us-gaap:Assets contextRef="segment" unitRef="USD" decimals="-6">999</us-gaap:Assets>
</xbrl>'''


class SecIndividualXbrlTests(unittest.TestCase):
    def test_extracts_annual_and_instant_standard_facts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "instance.xml"
            path.write_text(XML, encoding="utf-8")
            rows = parse_instance(path, "WMT", "2025-03-14",
                                  "2025-03-14 16:40:52", "acc")
        self.assertEqual(len(rows), 3)
        annual = next(r for r in rows if r["tag"] == "Revenues"
                      and r["period_kind"] == "duration" and r["annual_duration"])
        self.assertEqual(annual["numeric_value"], 680985000000)
        self.assertEqual(annual["period_end"], "2025-01-31")
        self.assertEqual(annual["filing_date"], "2025-03-14")

    def test_asof_selection_excludes_quarters_and_future_filings(self):
        rows = [
            {"filing_date":"2025-03-14", "period_end":"2025-01-31",
             "period_kind":"duration", "annual_duration":True,
             "is_nil":False, "tag":"Revenues"},
            {"filing_date":"2025-03-14", "period_end":"2025-01-31",
             "period_kind":"duration", "annual_duration":False,
             "is_nil":False, "tag":"Quarter"},
            {"filing_date":"2025-07-02", "period_end":"2025-01-31",
             "period_kind":"duration", "annual_duration":True,
             "is_nil":False, "tag":"Future filing"},
        ]
        selected = select_asof(rows, "2025-07-01", "duration")
        self.assertEqual([r["tag"] for r in selected], ["Revenues"])

    def test_instant_facts_only_selected_for_instant_inputs(self):
        row = {"filing_date":"2025-03-14", "period_end":"2025-01-31",
               "period_kind":"instant", "annual_duration":False,
               "is_nil":False, "tag":"Assets"}
        self.assertEqual(select_asof([row], "2025-07-01", "instant"), [row])
        self.assertEqual(select_asof([row], "2025-07-01", "duration"), [])


if __name__ == "__main__":
    unittest.main()
