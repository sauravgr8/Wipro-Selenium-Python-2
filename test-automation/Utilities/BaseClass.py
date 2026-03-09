# Utilities/BaseClass.py
# All test classes inherit from this class.
# It provides a logger and a screenshot helper.

import inspect
import logging
import os
import time

import pytest

REPORTS_DIR     = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Reports")
SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Screenshots")
LOG_FILE        = os.path.join(REPORTS_DIR, "test_run.log")


@pytest.mark.usefixtures("setup")
class BaseClass:

    def getLogger(self):
        # Creates a logger named after the test method that called it
        caller_name = inspect.stack()[1][3]
        logger = logging.getLogger(caller_name)

        if not logger.handlers:
            os.makedirs(REPORTS_DIR, exist_ok=True)
            formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

            # Write logs to a file
            file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
            file_handler.setFormatter(formatter)

            # Also print logs to the console
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)

            logger.addHandler(file_handler)
            logger.addHandler(console_handler)
            logger.setLevel(logging.DEBUG)

        return logger

    def capture_screenshot(self, name="screenshot"):
        # Save a screenshot to the Screenshots folder
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        path = os.path.join(SCREENSHOTS_DIR, filename)
        self.driver.save_screenshot(path)
        return path
