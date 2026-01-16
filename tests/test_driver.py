from utils.logger import get_logger
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By as BY
from selenium.webdriver.common.keys import Keys




EMAIL = (BY.ID, "APjFqb")

logger = get_logger(__name__)

def test_driver(driver):
    base = BasePage(driver, logger)
    base.send_keys(EMAIL, "Youtube" + Keys.ENTER)
    logger.info("Simple Driver Test")