# PageObjects/DashboardPage.py
# Page Object for the navigation bar / homepage of phptravels.net

from selenium.webdriver.common.by import By

from PageObjects.BasePage import BasePage


class DashboardPage(BasePage):

    BASE_URL = "https://phptravels.net"

    # -- Locators (navigation links) --
    FLIGHTS_NAV_LOC = (By.CSS_SELECTOR, "a[href='https://phptravels.net/flights']")
    STAYS_NAV_LOC   = (By.CSS_SELECTOR, "a[href*='phptravels.net/stays'], a[href*='/hotels']")
    TOURS_NAV_LOC   = (By.CSS_SELECTOR, "a[href*='phptravels.net/tours']")
    CARS_NAV_LOC    = (By.CSS_SELECTOR, "a[href*='phptravels.net/cars']")
    VISA_NAV_LOC    = (By.CSS_SELECTOR, "a[href*='phptravels.net/visa']")

    def __init__(self, driver):
        super().__init__(driver)

    # -- Go to pages by clicking nav links --
    def navigate_to_home(self):
        self.driver.get(self.BASE_URL)

    def go_to_flights(self):
        self.click(self.FLIGHTS_NAV_LOC)

    def go_to_stays(self):
        self.click(self.STAYS_NAV_LOC)

    def go_to_tours(self):
        self.click(self.TOURS_NAV_LOC)

    def go_to_cars(self):
        self.click(self.CARS_NAV_LOC)

    # -- Go to pages directly via URL (faster) --
    def open_flights_page(self):
        self.driver.get(f"{self.BASE_URL}/flights")

    def open_stays_page(self):
        self.driver.get(f"{self.BASE_URL}/stays")

    def open_tours_page(self):
        self.driver.get(f"{self.BASE_URL}/tours")

    def open_cars_page(self):
        self.driver.get(f"{self.BASE_URL}/cars")

    # -- Check if nav links exist --
    def is_flights_link_present(self):
        return len(self.driver.find_elements(*self.FLIGHTS_NAV_LOC)) > 0

    def is_stays_link_present(self):
        return len(self.driver.find_elements(*self.STAYS_NAV_LOC)) > 0
