import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.tip_calculator_page import TipCalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_tip_calculator(driver):
    side_menu = SideMenuPage(driver)
    tip_page = TipCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Tip Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        print("Will click on the side menu item for Tip Calculator")
        side_menu.go_tip_calculator()
        is_displayed, page_title = tip_page.verify_loaded()

        assert is_displayed, "Tip on header is not displayed"
        assert page_title == "Tip on", f"Expected page title 'Tip on' but found '{page_title}'"


@pytest.mark.parametrize(
    "test_data_bill, test_data_tip, expected_value, transaction_suffix",
    [
        ("100", "20", 120.0, "1"),
        ("375", "12", 420.0, "2"),
    ],
)

def test_perform_tip_calculation(driver, test_data_bill, test_data_tip, expected_value, transaction_suffix):
    tip_page = TipCalculatorPage(driver)

    with appium_transaction(f"Perform Tip Calculation {transaction_suffix}"):
        print(f"Will calculate the total bill amount for a {test_data_bill} bill with a {test_data_tip} % tip")
        output = tip_page.calculate_tip(test_data_bill, test_data_tip)
        print(f"Calculated the total bill amount - will confirm it's "f"{expected_value}")
        assert output == expected_value, f"Expected {expected_value} but got {output}"
