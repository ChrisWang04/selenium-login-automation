import os
import sys

import pytest
from selenium import webdriver


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
