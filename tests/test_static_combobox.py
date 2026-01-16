from utils.logger import get_logger
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By as BY
from selenium.webdriver.common.keys import Keys

GENDER = (BY.CSS_SELECTOR, "#exampleFormControlSelect1")
logger = get_logger(__name__)

def test_driver(driver):
    base = BasePage(driver, logger)
    base.select_values_from_static_combo_box(GENDER, "Male")
    gender=base.retrieve_dynamic_text(GENDER)
    assert gender == "Male"
