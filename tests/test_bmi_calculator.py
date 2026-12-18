import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.bmi_calculator_page import BMICalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_bmi_calculator(driver):
    side_menu = SideMenuPage(driver)
    bmi_calculator_page = BMICalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access BMI Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        print("Will click on the side menu item for BMI Calculator")
        side_menu.click_bmi_calculator()
        is_displayed, page_title = bmi_calculator_page.verify_loaded()

        assert is_displayed, "BMI Calculator header is not displayed"
        assert page_title == "BMI Calculator", f"Expected page title 'BMI Calculator' but found '{page_title}'"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation1(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_kg = 125
    test_data_height_in_cm = 190
    test_data_age = 38
    test_data_gender = "Male"
    expected_bmi_category_value = "Obese Class I"
    expected_bmi_value = "34.63"

    with appium_transaction("Perform BMI Calculation1"):
        bmi_calculator.enter_weight_in_kg(test_data_weight_in_kg)
        bmi_calculator.enter_height_in_cm(test_data_height_in_cm)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation2(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_kg = 54
    test_data_height_in_cm = 167
    test_data_age = 21
    test_data_gender = "Female"
    expected_bmi_category_value = "Normal"
    expected_bmi_value = "19.36"

    with appium_transaction("Perform BMI Calculation2"):
        bmi_calculator.click_back_button()
        bmi_calculator.enter_weight_in_kg(test_data_weight_in_kg)
        bmi_calculator.enter_height_in_cm(test_data_height_in_cm)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation3(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_kg = 91
    test_data_height_in_cm = 157
    test_data_age = 23
    test_data_gender = "Female"
    expected_bmi_category_value = "Obese Class II"
    expected_bmi_value = "36.92"

    with appium_transaction("Perform BMI Calculation3"):
        bmi_calculator.click_back_button()
        bmi_calculator.enter_weight_in_kg(test_data_weight_in_kg)
        bmi_calculator.enter_height_in_cm(test_data_height_in_cm)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation4(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_kg = 65
    test_data_height_in_cm = 195
    test_data_age = 25
    test_data_gender = "Male"
    expected_bmi_category_value = "Underweight"
    expected_bmi_value = "17.09"

    with appium_transaction("Perform BMI Calculation4"):
        bmi_calculator.click_back_button()
        bmi_calculator.enter_weight_in_kg(test_data_weight_in_kg)
        bmi_calculator.enter_height_in_cm(test_data_height_in_cm)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation5(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_lbs = 250
    test_data_height_in_ft = 5
    test_data_height_in_inches = 6
    test_data_age = 40
    test_data_gender = "Male"
    expected_bmi_category_value = "Obese Class III"
    expected_bmi_value = "40.35"

    with appium_transaction("Perform BMI Calculation5"):
        bmi_calculator.click_back_button()
        bmi_calculator.enter_weight_in_lb(test_data_weight_in_lbs)
        bmi_calculator.enter_height_in_ft_in(test_data_height_in_ft,test_data_height_in_inches)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"

@pytest.mark.timeout(175)
def test_perform_bmi_calculation6(driver):
    bmi_calculator = BMICalculatorPage(driver)

    test_data_weight_in_kg = 50
    test_data_height_in_ft = 5
    test_data_height_in_inches = 4
    test_data_age = 20
    test_data_gender = "Female"
    expected_bmi_category_value = "Normal"
    expected_bmi_value = "18.92"

    with appium_transaction("Perform BMI Calculation6"):
        bmi_calculator.click_back_button()
        bmi_calculator.enter_weight_in_kg(test_data_weight_in_kg)
        bmi_calculator.enter_height_in_ft_in(test_data_height_in_ft,test_data_height_in_inches)
        bmi_calculator.enter_age(test_data_age)
        bmi_calculator.select_gender(test_data_gender)
        bmi_value, bmi_category_value = bmi_calculator.click_calculate_button()
        assert (expected_bmi_value in bmi_value) or (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value) or (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"
