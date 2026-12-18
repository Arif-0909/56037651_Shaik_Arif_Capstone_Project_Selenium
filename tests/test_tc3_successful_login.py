import os
from pathlib import Path
from dotenv import load_dotenv

from pages.login_page import LoginPage
from pages.manager_home_page import ManagerHomePage
from utils.excel_utils import ExcelUtils

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def test_tc3_successful_login(driver):
    excel_path = ROOT / os.getenv("EXCEL_FILE", "test_data/TestData.xlsx")
    user_id, password = ExcelUtils.get_login_credentials(
        excel_path, os.getenv("EXCEL_SHEET", "Credentials")
    )

    login_page = LoginPage(driver, int(os.getenv("EXPLICIT_WAIT", "10")))
    login_page.open(os.getenv("BASE_URL"))
    login_page.login(user_id, password)

    expected_title = os.getenv("MANAGER_HOME_PAGE_TITLE")
    actual_title = driver.title
    assert actual_title == expected_title, (
        "Login did not reach the expected manager home page. "
        f"Expected '{expected_title}', got '{actual_title}'. "
        "Check that the credentials in Excel are valid and have not expired."
    )

    # Also verify that the Manager page content is available after login.
    home_page = ManagerHomePage(driver, int(os.getenv("EXPLICIT_WAIT", "10")))
    assert home_page.manager_link().is_displayed()
