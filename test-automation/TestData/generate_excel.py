# TestData/generate_excel.py
# Run this script once to create TestData/flights_data.xlsx
# After that, just open the Excel file and edit the values directly.
#
# Usage:
#   cd test-automation
#   python TestData/generate_excel.py

import os
import openpyxl

OUTPUT = os.path.join(os.path.dirname(__file__), "flights_data.xlsx")

wb = openpyxl.Workbook()
wb.remove(wb.active)  # remove default blank sheet


def add_sheet(wb, name, headers, rows):
    ws = wb.create_sheet(name)
    ws.append(headers)
    for row in rows:
        ws.append(row)


# Sheet 1: OnewaySearches
# departure column = actual date string in DD-MM-YYYY format
add_sheet(wb, "OnewaySearches",
    headers=["id", "from_query", "from_partial", "to_query", "to_partial",
             "departure", "flight_class", "adults", "children", "infants"],
    rows=[
        ["TC_OW_01", "Delhi",    "DEL", "Mumbai",      "BOM", "08-04-2026", "economy",  1, 0, 0],
        ["TC_OW_02", "London",   "LHR", "Dubai",       "DXB", "23-04-2026", "business", 2, 0, 0],
        ["TC_OW_03", "New York", "JFK", "Los Angeles", "LAX", "28-03-2026", "economy",  1, 0, 0],
    ]
)

# Sheet 2: RoundtripSearches
add_sheet(wb, "RoundtripSearches",
    headers=["id", "from_query", "from_partial", "to_query", "to_partial",
             "departure", "return_date", "flight_class", "adults", "children", "infants"],
    rows=[
        ["TC_RT_01", "Delhi",    "DEL", "Mumbai",    "BOM", "08-04-2026", "15-04-2026", "economy",  1, 0, 0],
        ["TC_RT_02", "New York", "JFK", "Paris",     "CDG", "07-05-2026", "21-05-2026", "first",    2, 1, 0],
        ["TC_RT_03", "London",   "LHR", "Singapore", "SIN", "28-04-2026", "08-05-2026", "business", 2, 0, 0],
    ]
)

# Sheet 3: DirectResults
add_sheet(wb, "DirectResults",
    headers=["from_code", "to_code", "flight_type", "flight_class",
             "departure", "adults", "children", "infants"],
    rows=[
        ["DEL", "BOM", "oneway", "economy", "08-04-2026", 1, 0, 0],
    ]
)

# Sheet 4: PassengerScenarios
add_sheet(wb, "PassengerScenarios",
    headers=["id", "adults", "children", "infants"],
    rows=[
        ["TC_PAX_01", 2, 1, 0],
        ["TC_PAX_02", 3, 2, 1],
    ]
)

# Sheet 5: Constants
add_sheet(wb, "Constants",
    headers=["key", "value"],
    rows=[
        ["FLIGHTS_URL",         "https://phptravels.net/flights"],
        ["EXPECTED_URL_PART",   "phptravels.net/flights"],
        ["EXPECTED_TITLE_PART", "PHPTRAVELS"],
    ]
)

wb.save(OUTPUT)
print(f"Excel file created: {OUTPUT}")
print(f"Sheets: {wb.sheetnames}")
