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
    "tip_type, bill, tip, tax, num_of_people, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix",
    [
        ("Post-tax", "200", "10", "10", 2, 242.0, 121.0, 22, 11, 1),
        ("Pre-tax", "200", "10", "10", 2, 240.0, 120, 20, 10, 2),
        ("Pre-tax", "500", "10", "25", 5, 675.0, 135.0, 50, 10, 3),
        ("Pre-tax", "900", "15", "20", 3, 1215.0, 405.0, 135.0, 45.00, 4),
        ("Post-tax", "750", "20", "20", 5, 1080.0, 216.0, 180.0, 36.00, 5),
    ],
    ids=[
        1,2,3,4,5
    ]
)

def test_perform_tip_calculation(driver, tip_type, bill, tip, tax, num_of_people, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix):
    tip_page = TipCalculatorPage(driver)

    with appium_transaction(f"Perform Tip Calculation {transaction_suffix}"):
        print(f"Will calculate the total bill amount for a {bill} bill with a {tip} % tip")
        total, total_per_person, tip, tip_per_person = tip_page.calculate_tip(tip_type, bill, num_of_people, tip, tax)

        assert total == float(expected_total), f"Expected total {expected_total} but got {total}"
        assert total_per_person == float(expected_total_per_person), f"Expected per person {expected_total_per_person} but got {total_per_person}"
        assert tip == float(expected_tip), f"Expected tip {expected_tip} but got {tip}"
        assert tip_per_person == float(expected_tip_per_person), f"Expected tip {expected_tip_per_person} but got {tip_per_person}"

