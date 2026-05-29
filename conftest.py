import pytest
from base.driver_manager import DriverManager
from pages.calculator_page import CalculatorPage

@pytest.fixture(scope="function")
def driver():

    driver = DriverManager.get_driver()

    yield driver

    driver.quit()

@pytest.fixture
def calculator_page(driver):

    return CalculatorPage(driver)