# PageObjects/FlightsPage.py
# Page Object for https://phptravels.net/flights
# Contains all locators and helper methods for the flight search form.

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.BasePage import BasePage


class FlightsPage(BasePage):

    # -----------------------------------------------------------------------
    # Locators - PAGE IDENTITY
    # -----------------------------------------------------------------------
    PAGE_TITLE_TEXT        = "Flights"           # expected substring of <title>

    # -----------------------------------------------------------------------
    # Locators - SEARCH FORM
    # -----------------------------------------------------------------------
    # From / Departure city autocomplete
    FROM_INPUT_LOC         = (By.XPATH, "//input[@placeholder='Departure City or Airport']")
    FROM_DROPDOWN_ITEM_LOC = (By.XPATH,
        "//div[contains(@x-show,'fromShouldShowDropdown')]//div[contains(@class,'hover:bg-gray-50') and contains(@class,'cursor-pointer')]"
    )

    # To / Arrival city autocomplete
    TO_INPUT_LOC           = (By.ID, "arrival_airport_input")
    TO_DROPDOWN_ITEM_LOC   = (By.XPATH,
        "//div[contains(@x-show,'toShouldShowDropdown')]//div[contains(@class,'hover:bg-gray-50') and contains(@class,'cursor-pointer')]"
    )

    # Departure date  (read-only, set via JS)
    DEPARTURE_DATE_LOC     = (By.NAME, "flights_departure_date")

    # Return date  (read-only, hidden until Round Trip selected)
    RETURN_DATE_LOC        = (By.NAME, "flights_return_date")
    RETURN_DATE_FIELD_LOC  = (By.ID, "return_date_field")

    # Flight type (hidden input keeps the selected value)
    FLIGHT_TYPE_HIDDEN_LOC = (By.NAME, "flight_type")
    # Visible trigger for the flight-type Alpine dropdown
    FLIGHT_TYPE_TRIGGER_LOC = (By.XPATH,
        "//input[@name='flight_type']/following-sibling::div[contains(@class,'input')]"
    )
    # Items inside the opened dropdown  (One Way / Round Trip)
    FLIGHT_TYPE_ITEMS_LOC  = (By.XPATH,
        "//input[@name='flight_type']/ancestor::div[contains(@class,'input-dropdown')]"
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'input-dropdown-item')]"
    )

    # Flight class (hidden input)
    CLASS_HIDDEN_LOC       = (By.NAME, "class")
    CLASS_TRIGGER_LOC      = (By.XPATH,
        "//input[@name='class']/following-sibling::div[contains(@class,'input')]"
    )
    CLASS_ITEMS_LOC        = (By.XPATH,
        "//input[@name='class']/ancestor::div[contains(@class,'input-dropdown')]"
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'input-dropdown-item')]"
    )

    # Passengers (hidden inputs carry the values)
    ADULTS_HIDDEN_LOC      = (By.NAME, "adults")
    CHILDREN_HIDDEN_LOC    = (By.NAME, "children")
    INFANTS_HIDDEN_LOC     = (By.NAME, "infants")
    # Visible trigger showing "N Passenger(s)"
    PASSENGER_TRIGGER_LOC  = (By.XPATH,
        "//input[@name='passengers']/following-sibling::div[contains(@class,'input')]"
    )
    # The counter spans inside the passenger panel (adults / children / infants)
    ADULTS_COUNTER_LOC     = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Adults']]"
        "//span[contains(@x-text,'adults')]"
    )
    CHILDREN_COUNTER_LOC   = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Children']]"
        "//span[contains(@x-text,'children')]"
    )
    INFANTS_COUNTER_LOC    = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Infants']]"
        "//span[contains(@x-text,'infants')]"
    )
    # +/- buttons per passenger type (Adults row)
    ADULTS_INC_LOC         = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Adults']]"
        "//button[@type='button' and contains(@\\@click,\"increment('adults')\")]"
    )
    ADULTS_DEC_LOC         = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Adults']]"
        "//button[@type='button' and contains(@\\@click,\"decrement('adults')\")]"
    )
    CHILDREN_INC_LOC       = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Children']]"
        "//button[@type='button' and contains(@\\@click,\"increment('children')\")]"
    )
    INFANTS_INC_LOC        = (By.XPATH,
        "//div[contains(@class,'input-dropdown-content')]"
        "//div[contains(@class,'rounded-xl')][.//div[text()='Infants']]"
        "//button[@type='button' and contains(@\\@click,\"increment('infants')\")]"
    )

    # Search / Submit button
    SEARCH_BTN_LOC         = (By.CSS_SELECTOR, "button[type='submit']")

    # Alert message shown for validation errors
    ALERT_LOC              = (By.CSS_SELECTOR, ".alert-error p")

    # -----------------------------------------------------------------------
    # Locators - RESULTS PAGE  (after navigation)
    # -----------------------------------------------------------------------
    # Results page shows an h1 with "Flights" text
    RESULTS_HEADING_LOC    = (By.CSS_SELECTOR, "h1, .page-header h1")
    # Price element  – currency symbols appear in results
    PRICE_LOC              = (By.XPATH, "//*[contains(@class,'price') or contains(text(),'$') or contains(text(),'USD')]")

    # -----------------------------------------------------------------------
    # jQuery UI Datepicker  – used to validate past-date restriction
    # -----------------------------------------------------------------------
    DATEPICKER_PREV_LOC    = (By.CSS_SELECTOR, ".ui-datepicker-prev")
    DATEPICKER_TODAY_LOC   = (By.CSS_SELECTOR, "td.ui-datepicker-today a")
    DATEPICKER_DISABLED_LOC = (By.CSS_SELECTOR, "td.ui-datepicker-unselectable.ui-state-disabled")

    def __init__(self, driver):
        super().__init__(driver)

    # Open the flights page and wait for the search button to appear
    def navigate_to_flights(self, url="https://phptravels.net/flights"):
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located(self.SEARCH_BTN_LOC))

    # ── Flight type ──────────────────────────────────────────────────────────
    def get_flight_type_value(self):
        return self.get_value(self.FLIGHT_TYPE_HIDDEN_LOC)

    def select_flight_type(self, flight_type):
        # Open the flight-type dropdown and pick One Way or Round Trip
        self.wait.until(EC.element_to_be_clickable(self.FLIGHT_TYPE_TRIGGER_LOC)).click()
        time.sleep(0.4)
        target_name = "One Way" if flight_type == "oneway" else "Round Trip"
        items = self.driver.find_elements(*self.FLIGHT_TYPE_ITEMS_LOC)
        for item in items:
            if target_name.lower() in item.text.lower():
                item.click()
                time.sleep(0.3)
                break

    def select_one_way(self):
        self.select_flight_type("oneway")

    def select_round_trip(self):
        self.select_flight_type("roundtrip")

    # ── Flight class ─────────────────────────────────────────────────────────
    def get_flight_class_value(self):
        return self.get_value(self.CLASS_HIDDEN_LOC)

    def select_flight_class(self, class_value):
        self.wait.until(EC.element_to_be_clickable(self.CLASS_TRIGGER_LOC)).click()
        time.sleep(0.4)
        items = self.driver.find_elements(*self.CLASS_ITEMS_LOC)
        for item in items:
            if class_value.replace("_", " ").lower() in item.text.lower():
                item.click()
                time.sleep(0.3)
                break

    # ── City / Airport search ────────────────────────────────────────────────
    def _type_and_get_results(self, input_locator, dropdown_locator, query):
        # Type in the field and wait for the autocomplete dropdown to appear
        field = self.wait.until(EC.element_to_be_clickable(input_locator))
        field.click()
        field.clear()
        field.send_keys(query)
        time.sleep(1.5)  # wait for the autocomplete API to respond
        self.wait.until(EC.visibility_of_all_elements_located(dropdown_locator))
        return self.driver.find_elements(*dropdown_locator)

    def enter_departure_city(self, query):
        return self._type_and_get_results(self.FROM_INPUT_LOC, self.FROM_DROPDOWN_ITEM_LOC, query)

    def select_departure_city(self, query, city_partial=""):
        # Type city name, then click the matching suggestion
        results = self.enter_departure_city(query)
        for item in results:
            if city_partial == "" or city_partial.lower() in item.text.lower():
                item.click()
                time.sleep(0.4)
                return item.text.strip()
        results[0].click()
        time.sleep(0.4)
        return results[0].text.strip()

    def enter_arrival_city(self, query):
        return self._type_and_get_results(self.TO_INPUT_LOC, self.TO_DROPDOWN_ITEM_LOC, query)

    def select_arrival_city(self, query, city_partial=""):
        results = self.enter_arrival_city(query)
        for item in results:
            if city_partial == "" or city_partial.lower() in item.text.lower():
                item.click()
                time.sleep(0.4)
                return item.text.strip()
        results[0].click()
        time.sleep(0.4)
        return results[0].text.strip()

    def get_from_input_value(self):
        return self.driver.find_element(*self.FROM_INPUT_LOC).get_attribute("value") or ""

    def get_to_input_value(self):
        return self.driver.find_element(*self.TO_INPUT_LOC).get_attribute("value") or ""

    # ── Dates ────────────────────────────────────────────────────────────────
    # Dates are in DD-MM-YYYY format, e.g. '15-06-2026'
    # The date inputs are read-only, so we set them using JavaScript

    def set_departure_date(self, date_str):
        self.set_value_via_js(self.DEPARTURE_DATE_LOC, date_str)

    def set_return_date(self, date_str):
        self.set_value_via_js(self.RETURN_DATE_LOC, date_str)

    def get_departure_date_value(self):
        return self.get_value(self.DEPARTURE_DATE_LOC)

    def get_return_date_value(self):
        return self.get_value(self.RETURN_DATE_LOC)

    def is_return_date_visible(self):
        return self.is_visible(self.RETURN_DATE_FIELD_LOC)

    # ── Passengers ───────────────────────────────────────────────────────────
    def open_passenger_dropdown(self):
        self.wait.until(EC.element_to_be_clickable(self.PASSENGER_TRIGGER_LOC)).click()
        time.sleep(0.3)

    def _click_passenger_js(self, inc_xpath, times):
        # Click a passenger +/- button using JavaScript to avoid overlay issues
        for _ in range(times):
            btn = self.driver.find_element(By.XPATH, inc_xpath)
            self.driver.execute_script("arguments[0].click();", btn)
            time.sleep(0.2)

    def increment_adults(self, count=1):
        self.open_passenger_dropdown()
        xpath = ("//div[contains(@class,'input-dropdown-content')]"
                 "//div[contains(@class,'rounded-xl')][.//div[text()='Adults']]"
                 "//button[contains(@class,'rounded-full')][last()]")
        self._click_passenger_js(xpath, count)

    def increment_children(self, count=1):
        self.open_passenger_dropdown()
        xpath = ("//div[contains(@class,'input-dropdown-content')]"
                 "//div[contains(@class,'rounded-xl')][.//div[text()='Children']]"
                 "//button[contains(@class,'rounded-full')][last()]")
        self._click_passenger_js(xpath, count)

    def increment_infants(self, count=1):
        self.open_passenger_dropdown()
        xpath = ("//div[contains(@class,'input-dropdown-content')]"
                 "//div[contains(@class,'rounded-xl')][.//div[text()='Infants']]"
                 "//button[contains(@class,'rounded-full')][last()]")
        self._click_passenger_js(xpath, count)

    def get_adults_count(self):
        return int(self.get_value(self.ADULTS_HIDDEN_LOC) or "1")

    def get_children_count(self):
        return int(self.get_value(self.CHILDREN_HIDDEN_LOC) or "0")

    def get_infants_count(self):
        return int(self.get_value(self.INFANTS_HIDDEN_LOC) or "0")

    def get_passenger_display_text(self):
        return self.driver.find_element(*self.PASSENGER_TRIGGER_LOC).text.strip()

    # ── Search button ────────────────────────────────────────────────────────
    def click_search(self):
        # Dismiss any open datepicker, then click the Search button via JS
        try:
            self.driver.find_element(*self.DEPARTURE_DATE_LOC).send_keys(Keys.ESCAPE)
        except Exception:
            pass
        time.sleep(0.3)
        btn = self.wait.until(EC.presence_of_element_located(self.SEARCH_BTN_LOC))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        time.sleep(0.2)
        self.driver.execute_script("arguments[0].click();", btn)

    def is_search_button_visible(self):
        return self.is_visible(self.SEARCH_BTN_LOC)

    def is_search_button_enabled(self):
        return self.is_enabled(self.SEARCH_BTN_LOC)

    # ── Alert text ───────────────────────────────────────────────────────────
    def get_alert_text(self):
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            el = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.ALERT_LOC))
            return el.text.strip()
        except Exception:
            return ""

    # ── Go directly to results page via URL ──────────────────────────────────
    def navigate_to_results_directly(self, from_code, to_code, flight_type,
                                     flight_class, departure, adults=1,
                                     children=0, infants=0, return_date=""):
        base = "https://phptravels.net/flights"
        if flight_type == "oneway":
            url = f"{base}/{from_code}/{to_code}/oneway/{flight_class}/{departure}/{adults}/{children}/{infants}"
        else:
            url = f"{base}/{from_code}/{to_code}/roundtrip/{flight_class}/{departure}/{return_date}/{adults}/{children}/{infants}"
        self.driver.get(url)
        time.sleep(3)  # wait for results to load

    # ── Results page helpers ─────────────────────────────────────────────────
    def get_results_heading(self):
        try:
            return self.wait.until(EC.presence_of_element_located(self.RESULTS_HEADING_LOC)).text.strip()
        except Exception:
            return ""

    def are_price_elements_present(self):
        return len(self.driver.find_elements(*self.PRICE_LOC)) > 0

    # ── Datepicker helpers ───────────────────────────────────────────────────
    def open_departure_datepicker(self):
        self.driver.find_element(*self.DEPARTURE_DATE_LOC).click()
        time.sleep(0.5)

    def count_disabled_past_dates(self):
        return len(self.driver.find_elements(*self.DATEPICKER_DISABLED_LOC))
