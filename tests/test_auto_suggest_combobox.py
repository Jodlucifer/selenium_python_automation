from utils.logger import get_logger
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By as BY

INPUT = (BY.CSS_SELECTOR, "#autosuggest")
COMBOBOX_LIST = (BY.CSS_SELECTOR, "li[class='ui-menu-item'] a")

logger = get_logger(__name__)

def test_driver(driver):
    base = BasePage(driver, logger)
    base.select_from_auto_suggest_combo_box(INPUT, COMBOBOX_LIST, "ind", "India")
    country = base.retrieve_dynamic_text(INPUT)
    assert country == "India"
