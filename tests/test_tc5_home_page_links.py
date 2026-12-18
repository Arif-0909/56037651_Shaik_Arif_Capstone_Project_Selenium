import os
from dotenv import load_dotenv
from pathlib import Path

from pages.manager_home_page import ManagerHomePage

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def test_tc5_validate_manager_and_new_customer_links(logged_in_driver):

    home_page = ManagerHomePage(
        logged_in_driver,
        int(os.getenv("EXPLICIT_WAIT", "10"))
    )

    assert home_page.manager_link().is_displayed(), (
        "Manager link is not displayed"
    )

    assert home_page.new_customer_link().is_displayed(), (
        "New Customer link is not displayed"
    )