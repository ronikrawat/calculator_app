import pytest

@pytest.mark.smoke
def test_addition(calculator_page):

    calculator_page.add_two_numbers()

    assert calculator_page.get_result() == "5"