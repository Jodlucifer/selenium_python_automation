from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """ base class """

    def __init__(self, driver, logger):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = logger


    def open(self, url):
        """
        Open url
        :param url:
        :return:
        """
        self.driver.get(url)

    def close(self):
        """
        Close webdriver
        :return:
        """
        self.driver.quit()

    def find_element(self, locator):
        """
        Find element using locator
        :param locator:
        :return:
        """
        return self.explicit_wait(locator)

    def find_elements(self, locator, timeout=10):
        """
        Find elements using locator
        :param locator:
        :param timeout:
        :return:
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def explicit_wait(self, locator):
        """
        Explicit wait for locator
        :param locator:
        :return:
        """
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.logger.info(f"Clicking {locator}")
        return self.explicit_wait(locator).click()

    def send_keys(self, locator, text):
        """
        Send given text to locator
        :param locator:
        :param text:
        :return:
            None
        """
        self.logger.info(f"Sending {text} to {locator}")
        self.explicit_wait(locator).send_keys(text)


    def retrieve_text(self, locator):
        """
        retrieve  text from locator
        :param locator:
        :return:
           text displayed on to locator
        """
        self.logger.info(f"Retrieving text from {locator}")
        text = self.explicit_wait(locator).text
        self.logger.info(f"Retrieved text {text} from {locator}")
        return text

    def retrieve_dynamic_text(self, locator):
        """
        retrieve dynamic text from locator
        :param locator:
        :return:
             dynamic text displayed on locator
        """
        text = self.explicit_wait(locator).get_attribute("value")
        self.logger.info(f"Retrieved dynamic text {text} from {locator}")
        return text

    def select_values_from_static_combo_box(self, locator, value):
        """
        Select given value from static combo box through visible text method
        :param locator:
        :param value:
        :return:
             None
        """
        self.logger.info(f"Selecting values from static combo box")
        try:
            Select(self.explicit_wait(locator)).select_by_value(value)
            self.logger.info(f"Selected {value}")
        except Exception as e:
            self.logger.info(f"Exception {e} occurred while checking {locator}")

    def select_from_auto_suggest_combo_box(self, locator, combobox_list_locator, search_text, value):
        """
        Select given value from auto suggest combo box through visible text method
        :param locator:
        :param combobox_list_locator:
        :param search_text:
        :param value:
        :return:
             None
        """
        self.logger.info(f"Selecting value from auto suggest combo box")
        try:
            self.send_keys(locator, search_text)
            values = self.find_elements(combobox_list_locator)
            for val in values:
                if val.text == value:
                    val.click()
                    self.logger.info(f"Selected {value}")
                    break
        except Exception as e:
            self.logger.info(f"Exception {e} occurred while checking {locator}")


    def check_checkbox(self, locator, checkbox_to_checked):
        """
        Checks given checkbox
        :param locator:
        :param checkbox_to_checked:
        :return:
        """
        try:
            values = self.find_elements(locator)
            for val in values:
                if val.get_attribute("value") == checkbox_to_checked:
                    val.click()
                    self.logger.info(f"Checked {checkbox_to_checked}")
                    assert val.is_selected()
                    break
        except Exception as e:
            self.logger.info(f"Exception {e} occurred while checking {locator}")


    def check_radiobutton(self, locator, radiobutton_to_checked):
        """
        Checks given checkbox
        :param locator:
        :param radiobutton_to_checked:
        :return:
        """
        try:
            values = self.find_elements(locator)
            for val in values:
                if val.get_attribute("value") == radiobutton_to_checked:
                    val.click()
                    self.logger.info(f"Checked {radiobutton_to_checked}")
                    assert val.is_selected()
                    break
        except Exception as e:
            self.logger.info(f"Exception {e} occurred while checking {locator}")


    def handle_alert_accept(self) -> str:
        """
        Accept alert
        :return:
           Alert Text
        """
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.accept()
        return text

    def handle_alert_dismiss(self) -> str:
        """
        Dismiss alert
        :return:
           Alert Text
        """
        alert= self.driver.switch_to.alert
        text= alert.text
        alert.dismiss()
        return text




