import pytest
from selenium.webdriver.common.by import By as BY
from src.pages.base_page import BasePage
from utils.logger import get_logger
from utils.com import assert_expected_vs_actual

logger = get_logger(__name__)

EDIT_BOX = (BY.CSS_SELECTOR, "#name")
ALERT_BTN = (BY.XPATH, "//input[@id='alertbtn']")

def test_alert(driver):
    base_page = BasePage(driver, logger)
    base_page.send_keys(EDIT_BOX, "KARTHIK")
    base_page.click(ALERT_BTN)
    text = base_page.handle_alert_accept()
    assert_expected_vs_actual("KARTHIK", text, "in")

