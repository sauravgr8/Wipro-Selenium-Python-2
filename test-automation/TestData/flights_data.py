# TestData/flights_data.py
# All test data is READ FROM EXCEL  →  TestData/flights_data.xlsx
#
# To change test data:
#   1. Open  TestData/flights_data.xlsx
#   2. Edit the values in the relevant sheet
#   3. Save and run tests — changes are picked up automatically
#
# If the Excel file doesn't exist yet, run:
#   python TestData/generate_excel.py

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from Utilities.ExcelUtils import ExcelUtils

# Load the Excel file once when tests start
_xl = ExcelUtils()

# ── Data loaded from each Excel sheet ────────────────────────────────────────
ONEWAY_SEARCHES    = _xl.get_oneway_searches()     # Sheet: OnewaySearches
ROUNDTRIP_SEARCHES = _xl.get_roundtrip_searches()  # Sheet: RoundtripSearches
DIRECT_RESULTS     = _xl.get_direct_results()      # Sheet: DirectResults
PASSENGER_SCENARIOS = _xl.get_passenger_scenarios() # Sheet: PassengerScenarios

# ── Site constants from Excel ─────────────────────────────────────────────────
_consts           = _xl.get_constants()            # Sheet: Constants
FLIGHTS_URL       = _consts.get("FLIGHTS_URL",       "https://phptravels.net/flights")
EXPECTED_URL_PART = _consts.get("EXPECTED_URL_PART", "phptravels.net/flights")
EXPECTED_TITLE_PART = _consts.get("EXPECTED_TITLE_PART", "PHPTravels")
