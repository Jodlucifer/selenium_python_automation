from selenium.webdriver.common.by import By
from base_page import BasePage

class CartPage(BasePage):

    def __init__(self, driver, logger):
        super().__init__(driver, logger)


    def add_items_to_cart(self, locator):
        available_items_count = self.find_elements(locator)
        for item in available_items_count:
            item.find_element(By.CSS_SELECTOR, ".quantity").click()