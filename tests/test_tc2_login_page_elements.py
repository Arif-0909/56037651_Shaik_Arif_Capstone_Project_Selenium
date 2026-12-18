import os
from dotenv import load_dotenv
from pathlib import Path

from pages.login_page import LoginPage

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def test_tc2_validate_login_page_elements(driver):

    login_page = LoginPage(
        driver,
        int(os.getenv("EXPLICIT_WAIT", "10"))
    )

    login_page.open(os.getenv("BASE_URL"))

    assert login_page.login_button().is_displayed()
    assert login_page.reset_button().is_displayed()
    assert login_page.user_id_field().is_displayed()
    assert login_page.password_field().is_displayed()