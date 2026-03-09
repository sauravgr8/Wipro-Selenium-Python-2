"""
PageObjects/BasePage.py

Base page - all page objects inherit from this class.
It holds the driver and provides simple helper methods
so we don't repeat the same Selenium code everywhere.
"""

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # ── Navigation ──────────────────────────────────────────────────────────
    def open(self, url):
        self.driver.get(url)

    def get_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    # ── Finding elements ────────────────────────────────────────────────────
    def find(self, locator):
        # Wait until the element is visible, then return it
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        # Wait until at least one element is present, then return all
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    # ── Actions ─────────────────────────────────────────────────────────────
    def click(self, locator):
        # Wait until clickable, then click
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        # Clear the field and type the text
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def js_click(self, locator):
        # Use JavaScript to click - useful when normal click is blocked by an overlay
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", el)
        self.driver.execute_script("arguments[0].click();", el)

    def set_value_via_js(self, locator, value):
        # Set value on a read-only input using JavaScript (e.g. date pickers)
        el = self.driver.find_element(*locator)
        self.driver.execute_script("""
            arguments[0].removeAttribute('readonly');
            arguments[0].value = arguments[1];
            arguments[0].dispatchEvent(new Event('change', {bubbles: true}));
            arguments[0].dispatchEvent(new Event('input',  {bubbles: true}));
        """, el, value)

    # ── Reading values ───────────────────────────────────────────────────────
    def get_text(self, locator):
        return self.find(locator).text.strip()

    def get_value(self, locator):
        return self.driver.find_element(*locator).get_attribute("value") or ""

    # ── Checking state ───────────────────────────────────────────────────────
    def is_visible(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    def is_enabled(self, locator):
        try:
            return self.driver.find_element(*locator).is_enabled()
        except Exception:
            return False

    # ── Dismiss open dropdowns ───────────────────────────────────────────────
    def press_escape(self):
        try:
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        except Exception:
            pass
        time.sleep(0.2)
