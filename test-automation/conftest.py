# conftest.py - Pytest setup file
# This file runs before every test.
# It launches Chrome and navigates to the flights page.

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = "https://phptravels.net/flights"
SCREENSHOTS_DIR = os.path.join(os.path.dirname(__file__), "Screenshots")


@pytest.fixture(scope="class")
def setup(request):
    # Set up Chrome browser options
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    # Start the browser
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)

    # Open the flights page and wait until the search form loads
    driver.get(BASE_URL)
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "button[type='submit']"))
    )

    # Attach driver to the test class so tests can use self.driver
    request.cls.driver = driver

    yield driver

    # Close the browser after all tests in the class are done
    driver.quit()
