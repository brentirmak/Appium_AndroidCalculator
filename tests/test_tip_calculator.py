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

@pytest.mark.timeout(175)
def test_perform_tip_calculation1(driver):
    tip_page = TipCalculatorPage(driver)

    test_data_bill = "100"
    test_data_tip = "20"
    expected_amount = 120.0

    with appium_transaction("Perform Tip Calculation1"):
        print("Clearing previous input on the Tip Page")
        tip_page.clear_previous_entries()
        print("Cleared previous input on the Tip Page")
        assert tip_page.verify_loaded(), "Tip header not found"
        print("Verify tip page loaded properly")

        print("Will calculate the tip and total values using the calculator")
        output = tip_page.calculate_tip(test_data_bill, test_data_tip)
        print(f"Calculated the tip and total values using the calculator - will confirm it's {expected_amount}")
        assert output == expected_amount, f"Expected {expected_amount} but got {output}"

@pytest.mark.timeout(175)
def test_perform_tip_calculation2(driver):
    tip_page = TipCalculatorPage(driver)

    test_data_bill = "375"
    test_data_tip = "12"
    expected_amount = 420.0

    with appium_transaction("Perform Tip Calculation2"):
        print("Clearing previous input on the Tip Page")
        tip_page.clear_previous_entries()
        print("Cleared previous input on the Tip Page")
        assert tip_page.verify_loaded(), "Tip header not found"
        print("Verify tip page loaded properly")

        print("Will calculate the tip and total values using the calculator")
        output = tip_page.calculate_tip(test_data_bill, test_data_tip)
        print(f"Calculated the tip and total values using the calculator - will confirm it's {expected_amount}")
        assert output == expected_amount, f"Expected {expected_amount} but got {output}"