from utils.logger import get_logger
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By as BY

CHECK_BOX = (BY.XPATH, "//input[@type='checkbox']")
RADIO_BUTTON = (BY.CSS_SELECTOR, ".radioButton")

logger = get_logger(__name__)

def test_check_box(driver):
    base = BasePage(driver, logger)
    base.check_checkbox(CHECK_BOX, "option2")
    base.check_radiobutton(RADIO_BUTTON, "radio1")
    print("Hi")

