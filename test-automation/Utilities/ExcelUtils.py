# Utilities/ExcelUtils.py
# Reads test data from TestData/flights_data.xlsx
# Dates are stored as text strings (DD-MM-YYYY) directly in the Excel file.

import os
import openpyxl

# Path to the Excel file
EXCEL_PATH = os.path.join(os.path.dirname(__file__), "..", "TestData", "flights_data.xlsx")


def to_int(value):
    # Safely convert a cell value to an integer
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def read_sheet(sheet_name):
    # Open the Excel file and read all rows from the given sheet
    # Returns a list of dicts — one dict per row, keys = column headers
    path = os.path.normpath(os.path.abspath(EXCEL_PATH))
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Excel file not found: {path}\n"
            f"Run this to create it:  python TestData/generate_excel.py"
        )
    wb      = openpyxl.load_workbook(path, data_only=True)
    ws      = wb[sheet_name]
    rows    = list(ws.iter_rows(values_only=True))
    headers = [str(h).strip() for h in rows[0]]   # first row = column names
    result  = []
    for row in rows[1:]:                           # remaining rows = data
        if all(v is None for v in row):            # skip empty rows
            continue
        result.append(dict(zip(headers, row)))
    return result


class ExcelUtils:

    def get_oneway_searches(self):
        data = []
        for row in read_sheet("OnewaySearches"):
            row["adults"]   = to_int(row.get("adults",   1))
            row["children"] = to_int(row.get("children", 0))
            row["infants"]  = to_int(row.get("infants",  0))
            # departure date is read directly from Excel as-is
            data.append(row)
        return data

    def get_roundtrip_searches(self):
        data = []
        for row in read_sheet("RoundtripSearches"):
            row["adults"]   = to_int(row.get("adults",   1))
            row["children"] = to_int(row.get("children", 0))
            row["infants"]  = to_int(row.get("infants",  0))
            # departure and return_date are read directly from Excel as-is
            data.append(row)
        return data

    def get_direct_results(self):
        rows = read_sheet("DirectResults")
        row  = rows[0]   # only one row needed
        row["adults"]   = to_int(row.get("adults",   1))
        row["children"] = to_int(row.get("children", 0))
        row["infants"]  = to_int(row.get("infants",  0))
        # departure date is read directly from Excel as-is
        return row

    def get_passenger_scenarios(self):
        data = []
        for row in read_sheet("PassengerScenarios"):
            row["adults"]   = to_int(row.get("adults",   1))
            row["children"] = to_int(row.get("children", 0))
            row["infants"]  = to_int(row.get("infants",  0))
            data.append(row)
        return data

    def get_constants(self):
        constants = {}
        for row in read_sheet("Constants"):
            key = str(row.get("key",   "")).strip()
            val = str(row.get("value", "")).strip()
            if key:
                constants[key] = val
        return constants
