import os
from dotenv import load_dotenv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def test_tc4_validate_manager_home_page_title(logged_in_driver):

    expected_title = os.getenv("MANAGER_HOME_PAGE_TITLE")

    actual_title = logged_in_driver.title

    assert actual_title == expected_title, (
        f"Expected title: {expected_title}, "
        f"Actual title: {actual_title}"
    )