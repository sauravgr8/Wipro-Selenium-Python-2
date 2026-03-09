# PHP Travels – Flight Booking Test Automation

> **Capstone Project** | Python · Selenium · Pytest · Page Object Model · Data-Driven Testing

---

## Project Overview

Automated UI test suite for the demo flight-booking application at
**https://phptravels.net/flights**.

| Item | Details |
|---|---|
| **Language** | Python 3.10+ |
| **Framework** | Selenium 4, Pytest 8 |
| **Pattern** | Page Object Model (POM) + Data-Driven |
| **Browser** | Google Chrome (ChromeDriver auto-managed) |
| **Reporting** | pytest-html – `Reports/report.html` |
| **Logging** | Python `logging` → `Reports/test_run.log` |
| **Screenshots** | Auto-captured on failure → `Screenshots/` |

---

## Project Structure

```
test-automation/
│
├── conftest.py               # Pytest fixtures (browser setup/teardown, screenshot on fail)
├── pytest.ini                # Pytest configuration & HTML-report settings
├── requirements.txt          # Python dependencies
│
├── PageObjects/
│   └── FlightsPage.py        # All locators + page-interaction methods (POM)
│
├── TestData/
│   └── flights_data.py       # Test data (cities, dates, passengers) – Data-Driven
│
├── Tests/
│   └── test_flights.py       # 10 test cases (TC001 – TC010)
│
├── Utilities/
│   └── BaseClass.py          # Base class: logger, screenshot, soft-assert helpers
│
├── Reports/
│   └── report.html           # Generated after test run
│
└── Screenshots/              # Failure screenshots + step captures
```

---

## Test Cases

| ID | Test Case | Status |
|---|---|---|
| TC001 | Verify flights page loads successfully | ✅ |
| TC002 | Search One-Way flight | ✅ |
| TC003 | Search Round-Trip flight | ✅ |
| TC004 | Select departure & arrival cities from autocomplete | ✅ |
| TC005 | Select a future departure date | ✅ |
| TC006 | Select number of passengers (adults / children / infants) | ✅ |
| TC007 | Search button is visible and clickable | ✅ |
| TC008 | Validate search results page is displayed | ✅ |
| TC009 | Verify price is displayed on results page | ✅ |
| TC010 | Validate no past-date selection is allowed | ✅ |

---

## Prerequisites

- **Python 3.10+** installed and on PATH
- **Google Chrome** browser installed
- `chromedriver` matching your Chrome version (or let `webdriver-manager` handle it)

---

## Installation

```bash
# 1. Clone or download this repository
git clone <your-repo-url>
cd test-automation

# 2. (Recommended) Create a virtual environment
python -m venv venv
# Activate on Windows:
venv\Scripts\activate
# Activate on Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Running Tests

### Run the full suite
```bash
pytest
```

### Run with verbose output + HTML report (already default via pytest.ini)
```bash
pytest -v --html=Reports/report.html --self-contained-html
```

### Run a single test
```bash
pytest Tests/test_flights.py::TestFlightSearch::test_TC001_flights_page_loads_successfully
```

### Run smoke tests only
```bash
pytest -m smoke
```

---

## Viewing the Report

After running, open `Reports/report.html` in any browser:

```bash
start Reports/report.html     # Windows
open  Reports/report.html     # Mac/Linux
```

---

## Architecture Details

### Page Object Model (POM)
`PageObjects/FlightsPage.py` encapsulates:
- All element locators as class-level tuples
- Helper methods for every user action (select trip type, enter city, set date, etc.)
- Zero test logic – only page interactions

### Data-Driven Testing
`TestData/flights_data.py` centralises:
- City codes and queries for airports
- Future departure / return dates (computed dynamically)
- Passenger count scenarios

### BaseClass
`Utilities/BaseClass.py` is the parent of every test class:
- `getLogger()` – per-test named logger
- `capture_screenshot(name)` – saves PNG to `Screenshots/`
- `soft_assert()` + `assert_all()` – collect failures without stopping mid-test

### conftest.py
- `setup` fixture (class scope) – launches Chrome, navigates to flights page, provides `self.driver`
- `pytest_runtest_makereport` hook – auto-screenshot on any test failure

---

## CI / GitHub Actions (optional)

```yaml
# .github/workflows/tests.yml
name: Flight Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install -r requirements.txt
      - run: pytest --headless
```

---

## Known Limitations

- The flights page uses **Alpine.js** reactive components; some date pickers and dropdowns
  require JavaScript injection or click-based interaction rather than standard `send_keys`.
- Network latency on the API-backed airport autocomplete necessitates deliberate `time.sleep`
  buffers (adjustable in `FlightsPage.py`).
- Some result-page assertions depend on whether the demo site returns live flight data;
  TC008 & TC009 validate URL structure and page-source keywords rather than specific fare data.

---

## Authors

Automation Team – PHPTravels Capstone Project  
Tools: Python · Selenium · Pytest · GitHub
