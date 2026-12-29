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

            assert is_displayed, "Tip on header is not displayed"
            assert page_title == "Tip on", f"Expected page title 'Tip on' but found '{page_title}'"
        except:
            time.sleep(5)
            print("2nd try - Checking to see if we're at Home screen")
            if not home.load_landing_page():
                print("Not at Home screen")

            print("2nd try - Will click on the side menu item for Tip Calculator")
            side_menu.go_tip_calculator()
            print("2nd try - Clicked on the side menu item for Tip Calculator - will verify that we're on the Tip Calculator page")
            is_displayed, page_title = tip_page.verify_loaded()

            assert is_displayed, "Tip on header is not displayed"
            assert page_title == "Tip on", f"Expected page title 'Tip on' but found '{page_title}'"

@pytest.mark.parametrize(
    "tip_type, bill, tip, num_of_people, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix",
    [
        ("Pre-tax", "100", "20", 1, 120.0, 120.0, 20, 20, 1),
        ("Pre-tax", "100", "20", 2, 120.0, 60, 20, 10, 2),
        ("Pre-tax", "200", "15", 1, 230.0, 230.0, 30, 30, 3),
        ("Pre-tax", "650", "10", 3, 715.0, 238.33, 65.00, 21.67, 4),
        ("Pre-tax", "1250", "5", 5, 1312.50, 262.50, 62.50, 12.50, 5),
        ("Pre-tax", "325", "12", 3, 364.00, 121.33, 39.00, 13.00, 6),
        ("Pre-tax", "180", "15", 6, 207.00, 34.50, 27.00, 4.50, 7),
        ("Pre-tax", "350", "18", 4, 413.00, 103.25, 63.00, 15.75, 8),
        ("Pre-tax", "525", "15", 2, 603.75, 301.88, 78.75, 39.38, 9),
        ("Pre-tax", "1600", "20", 8, 1920.00, 240.00, 320.00, 40.00, 10),
    ],
    ids=[
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    ]
)

def test_perform_tip_calculation(driver, tip_type, bill, tip, num_of_people, expected_total, expected_total_per_person, expected_tip, expected_tip_per_person, transaction_suffix):
    tip_page = TipCalculatorPage(driver)

    with appium_transaction(f"Perform Tip Calculation {transaction_suffix}"):
        print(f"Will calculate the total bill amount for a {bill} bill with a {tip} % tip")
        total, total_per_person, tip, tip_per_person = tip_page.calculate_tip(tip_type, bill, num_of_people, tip)

        assert total == float(expected_total), f"Expected total {expected_total} but got {total}"
        assert total_per_person == float(expected_total_per_person), f"Expected per person {expected_total_per_person} but got {total_per_person}"
        assert tip == float(expected_tip), f"Expected tip {expected_tip} but got {tip}"
        assert tip_per_person == float(expected_tip_per_person), f"Expected tip {expected_tip_per_person} but got {tip_per_person}"

