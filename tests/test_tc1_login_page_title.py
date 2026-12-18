import os
from dotenv import load_dotenv
from pathlib import Path

from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def test_tc1_validate_login_page_title(driver):

    url = os.getenv("BASE_URL")
    expected_title = os.getenv("LOGIN_PAGE_TITLE")

    login_page = LoginPage(
        driver,
        int(os.getenv("EXPLICIT_WAIT", "10"))
    )

    login_page.open(url)

    print("Current URL:", driver.current_url)

    WebDriverWait(driver, 20).until(
        lambda d: d.title != ""
    )

    actual_title = driver.title

    print("Actual Title:", actual_title)
    print("Expected Title:", expected_title)

    assert actual_title == expected_title, (
        f"Expected: {expected_title}, Actual: {actual_title}"
    )