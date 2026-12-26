import pytest
from pages.home_page import HomePage
from pages.scientific_calculator_page import ScientificCalculatorPage
from utils.helpers import appium_transaction


@pytest.mark.timeout(300)
def test_access_basic_calculator(driver):
    home = HomePage(driver)
    calc = ScientificCalculatorPage(driver)

    with appium_transaction("Access Basic Calculator"):
        if not home.load_landing_page():
            print("Not at Home screen")

        calc.open_from_home()
        is_displayed, page_title = calc.verify_loaded()

        assert is_displayed, "Basic Calculator header is not displayed"
        assert page_title == "Basic Calculator", f"Expected page title 'Basic Calculator' but found '{page_title}'"


@pytest.mark.parametrize(
    "test_number1, test_unit, test_function, expected_result, transaction_suffix",
    [
        ("5", "radians", "sin", "-0.95892", "1"),
        ("0.5", "radians", "sin", "0.47943", "2"),
        ("37", "degrees", "sin", "0.60182", "3"),
        ("0.75", "degrees", "sin", "0.01309", "4"),
        ("10", "radians", "cos", "-0.83907", "5"),
        ("22", "radians", "cos", "-0.99996", "6"),
        ("22", "degrees", "cos", "0.92718", "7"),
        ("987", "degrees", "cos", "-0.05234", "8"),
        ("5555", "radians", "tan", "0.78284", "9"),
        ("0.33", "radians", "tan", "0.34252", "10"),
        ("250", "degrees", "tan", "2.74748", "11"),
        ("11", "degrees", "tan", "0.19438", "12"),
        ("10", "n/a", "log", "1", "13"),
        ("100", "n/a", "log", "2", "14"),
        ("2", "3", "power", "8", "15"),
        ("4", "4", "power", "256", "16"),
        ("360", "n/a", "square_root", "18.97367", "17"),
        ("100", "n/a", "square_root", "10", "18"),
        ("8", "n/a", "cube_root", "2", "19"),
        ("65", "n/a", "cube_root", "4.02073", "20"),
        ("5", "n/a", "factorial", "120", "21"),
        ("8", "n/a", "factorial", "40320", "22"),
        {"5","n/a","ln","1.60944","23"},
        {"400","n/a","ln","5.99146","24"},
    ],
    ids=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24]
)
@pytest.mark.timeout(175)
def test_perform_scientific_calculation(driver, test_number1, test_unit, test_function, expected_result, transaction_suffix):
    calc = ScientificCalculatorPage(driver)

    with appium_transaction(f"Perform Scientific Calculation with {test_function} {test_unit}"):
        print(f"Will perform scientific calculation - {test_number1} {test_function} {test_unit}")

        if not calc.verify_loaded():
            calc.open_from_home()
        calc.clear_input()

        print("Will select Scientific calculation by clicking on the Simple button to toggle")
        calc.select_scientific_calculator_type()
        print("Selected Scientific calculation type")

        if test_function == "sin":
            output = calc.calculate_sin(test_number1, test_unit)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "cos":
            output = calc.calculate_cos(test_number1, test_unit)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "tan":
            output = calc.calculate_tan(test_number1, test_unit)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "log":
            output = calc.calculate_log(test_number1)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "power":
            output = calc.calculate_power(test_number1, test_unit)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "square_root":
            output = calc.calculate_square_root(test_number1)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "cube_root":
            output = calc.calculate_cube_root(test_number1)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
        if test_function == "factorial":
            output = calc.calculate_factorial(test_number1)
            output_value = output.replace(",", "")
            assert output_value == f"= {expected_result}", f"Expected {expected_result} but got {output}"
