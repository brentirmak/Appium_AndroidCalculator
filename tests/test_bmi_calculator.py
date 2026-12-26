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

@pytest.mark.parametrize(
    "weight, weight_unit, height_cm, height_ft, height_in, height_unit, age, gender, expected_bmi_category_value, expected_bmi_value, transaction_suffix",
    [
        ("125", "kg", "190", "n/a", "n/a", "cm", 38, "Male", "Obese Class I", "34.63", 1),
        ("54", "kg", "167", "n/a", "n/a", "cm", 21, "Female", "Normal", "19.36", 2),
        ("91", "kg", "157", "n/a", "n/a", "cm", 23, "Female", "Obese Class II", "36.92", 3),
        ("65", "kg", "195", "n/a", "n/a", "cm", 25, "Male", "Underweight", "17.09", 4),
        ("250", "lbs", "n/a", "5", "6", "ft-in", 40, "Male", "Obese Class III", "40.35", 5),
        ("50", "lbs", "n/a", "5", "4", "ft-in", 20, "Female", "Underweight", "8.58", 6),
        ("132", "lbs", "n/a", "5", "6", "ft-in", 26, "Female", "Normal", "21.30", 7),
        ("245", "lbs", "n/a", "6", "3", "ft-in", 50, "Male", "Obese Class I", "30.62", 8),
        ("99", "kg", "n/a", "6", "4", "ft-in", 55, "Male", "Overweight", "26.57", 9),
        ("50", "kg", "n/a", "5", "0", "ft-in", 35, "Female", "Normal", "21.53", 10),
    ],
    ids=[1,2,3,4,5,6,7,8,9,10]
)

@pytest.mark.timeout(175)
def test_perform_bmi_calculation(driver, weight, weight_unit, height_cm, height_ft, height_in, height_unit, age, gender, expected_bmi_category_value, expected_bmi_value, transaction_suffix):
    bmi_calculator = BMICalculatorPage(driver)

    with appium_transaction(f"Perform BMI Calculation {transaction_suffix}"):
        print(f"Will perform BMI Calculation for ")
        print(f"Weight: {weight} {weight_unit}")
        print(f"Height: {height_cm} (or {height_ft}' {height_in}\") {height_unit}")
        print(f"Age: {age} Gender:  {gender}")

        if transaction_suffix > 1:
            print("Will attempt to click on back button")
            bmi_calculator.click_back_button()
            print("Clicked on back button")

        bmi_value, bmi_category_value = bmi_calculator.calculate_bmi(weight, weight_unit, height_cm, height_ft, height_in, height_unit, age, gender)
        assert (expected_bmi_value in bmi_value), f"Expected {expected_bmi_value} but got {bmi_value}"
        assert (expected_bmi_category_value in bmi_category_value), f"Expected {expected_bmi_category_value} but got {bmi_category_value}"
