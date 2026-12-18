import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver

from pages.login_page import LoginPage
from utils.excel_utils import ExcelUtils


PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")


def get_setting(name, default=None):
    value = os.getenv(name, default)
    if value is None or value == "":
        raise ValueError(f"Missing '{name}' in the .env file.")
    return value


def create_driver():
    browser = get_setting("BROWSER", "chrome").lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError("BROWSER must be either 'chrome' or 'edge' in .env")

    return driver


@pytest.fixture
def driver():
    browser_driver = create_driver()
    browser_driver.implicitly_wait(2)
    yield browser_driver
    browser_driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    base_url = get_setting("BASE_URL")
    excel_file = PROJECT_ROOT / get_setting("EXCEL_FILE", "test_data/TestData.xlsx")
    sheet_name = get_setting("EXCEL_SHEET", "Credentials")
    wait_time = int(get_setting("EXPLICIT_WAIT", "10"))

    user_id, password = ExcelUtils.get_login_credentials(excel_file, sheet_name)

    login_page = LoginPage(driver, wait_time)
    login_page.open(base_url)
    login_page.login(user_id, password)
    yield driver
