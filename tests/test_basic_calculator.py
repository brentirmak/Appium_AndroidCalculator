import pytest
from pages.home_page import HomePage
from pages.basic_calculator_page import BasicCalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_basic_calculator(driver):
    home = HomePage(driver)
    calc = BasicCalculatorPage(driver)

    with appium_transaction("Access Basic Calculator"):
        if not home.load_landing_page():
            print("Not at Home screen")

        calc.open_from_home()
        is_displayed, page_title = calc.verify_loaded()

        assert is_displayed, "Basic Calculator header is not displayed"
        assert page_title == "Basic Calculator", f"Expected page title 'Basic Calculator' but found '{page_title}'"

@pytest.mark.parametrize(
    "test_number1, test_number2, test_operator, expected_result, transaction_suffix",
    [
        ("30", "50", "+", "80", "1"),
        ("250", "75", "+", "325", "2"),
        ("23.75", "21.25", "+", "45", "3"),
        ("3.002", "6.985", "+", "9.987", "4"),
        ("1000", "300", "-", "700", "5"),
        ("66", "11", "-", "55", "6"),
        ("625.37", "88.4", "-", "536.97", "7"),
        ("95236.4258", "526.25", "-", "94710.1758", "8"),
        ("75", "15", "/", "5", "9"),
        ("1200", "4", "/", "300", "10"),
        ("89.3", "0.47", "/", "190", "11"),
        ("862.55", "3.8", "/", "226.98684", "12"),
        ("12", "12", "*", "144", "13"),
        ("89", "3", "*", "267", "14"),
        ("56.333", "8.21", "*", "462.49393", "15"),
        ("5555", "936.22", "*", "5200702.1", "16"),
    ],
    ids=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
)

@pytest.mark.timeout(175)
def test_perform_basic_calculation(driver, test_number1, test_number2, test_operator, expected_result, transaction_suffix):
    calc = BasicCalculatorPage(driver)

    with appium_transaction(f"Perform Basic Calculation with {test_operator} {transaction_suffix}"):
        print(f"Will perform basic calculation - {test_number1} {test_operator} {test_number2}")

        if not calc.verify_loaded():
            calc.open_from_home()
        calc.clear_input()

        if test_operator == "+":
            output = calc.calculate_addition(test_number1,test_number2)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_operator == "-":
            output = calc.calculate_subtraction(test_number1,test_number2)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_operator == "/":
            output = calc.calculate_division(test_number1,test_number2)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_operator == "*":
            output = calc.calculate_multiplication(test_number1,test_number2)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"

