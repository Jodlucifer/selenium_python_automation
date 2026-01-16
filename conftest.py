import pytest
from selenium import webdriver
from utils.logger import get_logger
logger = get_logger(__name__)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store",default="chrome", help = "Select browser",
                     choices=["chrome", "firefox", "edge"])
    parser.addoption("--url", action="store", default="http://google.com", help = "Provide url")

@pytest.fixture(scope="session")
def driver(request):
     """ driver fixture """
     browser = request.config.getoption("--browser")
     url = request.config.getoption("--url")
     match browser:
          case "chrome":
               driver = webdriver.Chrome()
               driver.maximize_window()
               driver.get(url)
               yield driver
               driver.quit()

          case "firefox":
               driver = webdriver.Firefox()
               driver.maximize_window()
               driver.get(url)
               yield driver
               driver.quit()

          case "edge":
               driver = webdriver.Edge()
               driver.maximize_window()
               driver.get(url)
               yield driver
               driver.quit()

          case "_":
               logger.info("Unspecified browser %s", browser)





