from base.base_page import BasePage
from locators.calculator_locators import CalculatorLocators

class CalculatorPage(BasePage):

    def add_two_numbers(self):

        self.click(CalculatorLocators.DIGIT_2)
        self.click(CalculatorLocators.PLUS)
        self.click(CalculatorLocators.DIGIT_3)
        self.click(CalculatorLocators.EQUALS)

    def get_result(self):
        return self.get_text(CalculatorLocators.RESULT)