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
    "test_data_bill, test_data_tip, expected_value, transaction_suffix",
    [
        ("100", "20", 120.0, "1"),
        ("125", "15", 143.75, "2"),
        ("650", "12", 728.00, "3"),
        ("9510", "18", 11221.80, "4"),
        ("250", "20", 300.00 , "5"),
        ("1000", "22", 1220.00 , "6"),
        ("350", "15", 402.50 , "7"),
        ("2500", "22", 3050.00 , "8"),
        ("5000", "25", 6250.00 , "9"),
        ("12000", "22.5", 14700.00 , "10"),
    ],
    ids=[
        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    ]
)

def test_perform_tip_calculation(driver, test_data_bill, test_data_tip, expected_value, transaction_suffix):
    tip_page = TipCalculatorPage(driver)

    with appium_transaction(f"Perform Tip Calculation {transaction_suffix}"):
        print(f"Will calculate the total bill amount for a {test_data_bill} bill with a {test_data_tip} % tip")
        output = tip_page.calculate_tip(test_data_bill, test_data_tip)
        print(f"Calculated the total bill amount - will confirm it's "f"{expected_value}")
        assert output == expected_value, f"Expected {expected_value} but got {output}"
