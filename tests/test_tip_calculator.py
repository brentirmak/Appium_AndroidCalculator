import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.tip_calculator_page import TipCalculatorPage
from utils.helpers import appium_transaction
import time

@pytest.mark.timeout(300)
def test_access_tip_calculator(driver):
    side_menu = SideMenuPage(driver)
    tip_page = TipCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Tip Calculator"):
        try:
            print("1st try - Checking to see if we're at Home screen")
            if not home.load_landing_page():
                print("Not at Home screen")

            print("1st try - Will click on the side menu item for Tip Calculator")
            side_menu.go_tip_calculator()
            print("1st try - Clicked on the side menu item for Tip Calculator - will verify that we're on the Tip Calculator page")
            is_displayed, page_title = tip_page.verify_loaded()

            assert is_displayed, "Tip header is not displayed"
            assert page_title == "Tip", f"Expected page title 'Tip' but found '{page_title}'"
        except:
            time.sleep(5)
            print("2nd try - Checking to see if we're at Home screen")
            if not home.load_landing_page():
                print("Not at Home screen")

            print("2nd try - Will click on the side menu item for Tip Calculator")
            side_menu.go_tip_calculator()
            print("2nd try - Clicked on the side menu item for Tip Calculator - will verify that we're on the Tip Calculator page")
            is_displayed, page_title = tip_page.verify_loaded()

            assert is_displayed, "Tip header is not displayed"
            assert page_title == "Tip", f"Expected page title 'Tip' but found '{page_title}'"

@pytest.mark.parametrize(
    "tip_type, bill, num_of_people, tip_format, tip, tax_format, tax, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix",
    [
        ("Post-tax", "200", 2, "%", "10", "%", "10", 242.0, 121.0, 22, 11, 1),
        ("Pre-tax", "200", 2, "%", "10", "%","10", 240.0, 120, 20, 10, 2),
        ("Pre-tax", "500", 5, "%", "10", "%","25", 675.0, 135.0, 50, 10, 3),
        ("Pre-tax", "900", 3, "%", "15", "%","20", 1215.0, 405.0, 135.0, 45.00, 4),
        ("Post-tax", "750", 5, "%", "20", "%","20", 1080.0, 216.0, 180.0, 36.00, 5),
        ("Post-tax", "1000", 6, "Value", "125", "%", "12", 1245.0, 207.50, 125.0, 20.83, 6),
        ("Post-tax", "1000", 10, "Value", "9", "%", "12", 1129.0, 112.90, 9.0, 0.90, 7),
        ("Post-tax", "175", 5, "%", "10", "%", "18", 227.15, 45.43, 20.65, 4.13, 8),
        ("Pre-tax", "2300", 8, "Value", "230", "%", "18", 2944.0, 368.0, 230.0, 28.75, 9),
        ("Post-tax", "1750", 4, "Value", "170", "%", "13", 2147.50, 536.88, 170.00, 42.50, 10),
        ("Pre-tax", "825", 6, "Value", "55", "Value", "99", 979.00, 163.17, 55.00, 9.17, 11),
        ("Pre-tax", "3000", 12, "%", "20", "Value", "350", 3950.00, 329.17, 600.00, 50.00, 12),
        ("Pre-tax", "145", 2, "%", "20", "%", "12", 191.40, 95.70, 29.00, 14.50, 13),
        ("Pre-tax", "390", 3, "Value", "78", "%", "15", 526.50, 175.50, 78.00, 26.00, 14),
        ("Post-tax", "5000", 14, "%", "20", "%", "10", 6600.00, 471.43, 1100.00, 78.57, 15),
        ("Post-tax", "10000", 25, "%", "25", "%", "15", 14375.00, 575.00, 2875.00, 115.00, 16),
        ("Pre-tax", "15000", 35, "Value", "3750.0", "%", "12", 20550.00, 587.14, 3750.00, 107.14, 17),
        ("Pre-tax", "888", 3, "%", "22", "%", "15", 1216.56, 405.52, 195.36, 65.12, 18),
        ("Pre-tax", "12500", 5, "%", "22", "Value", "1875", 17125.00, 3425.00, 2750.00, 550.00, 19),
        ("Post-tax", "467.50", 3, "Value", "84.15", "Value", "85", 636.65, 212.22, 84.15, 28.05, 20),
    ],
    ids=[
        1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20
    ]
)

def test_perform_tip_calculation(driver, tip_type, bill, num_of_people, tip_format, tip, tax_format, tax, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix):
    tip_page = TipCalculatorPage(driver)

    with appium_transaction(f"Perform Tip Calculation {transaction_suffix}"):
        print(f"Will calculate the total bill amount for a {bill} bill with a {tip} % tip")
        total, total_per_person, tip, tip_per_person = tip_page.calculate_tip(tip_type, bill, num_of_people, tip_format, tip, tax_format, tax)

        assert total == float(expected_total), f"Expected total {expected_total} but got {total}"
        assert total_per_person == float(expected_total_per_person), f"Expected per person {expected_total_per_person} but got {total_per_person}"
        assert tip == float(expected_tip), f"Expected tip {expected_tip} but got {tip}"
        assert tip_per_person == float(expected_tip_per_person), f"Expected tip {expected_tip_per_person} but got {tip_per_person}"

