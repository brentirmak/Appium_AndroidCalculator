import pytest
import time
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.loan_calculator_page import LoanCalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_loan_calculator(driver):
    side_menu = SideMenuPage(driver)
    loan_calculator_page = LoanCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Loan Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")
        print("Will click on the side menu item for Loan Calculator")
        side_menu.click_loan_calculator()
        is_displayed, page_title = loan_calculator_page.verify_loaded()

        assert is_displayed, "Loan header is not displayed"
        assert page_title == "Loan", f"Expected page title 'Loan' but found '{page_title}'"

@pytest.mark.parametrize(
    "loan_principle_amount, interest_percentage, interest_term, expected_total_payment_amount, expected_total_interest_amount, transaction_suffix",
    [
        (952680, 3.7, 24, 989397.87, 36717.87, 1),
        (222500, 2.9, 36, 232447.60, 9947.60, 2),
        (658350, 3.25, 60, 712732.45, 54382.45, 3),
        (895250, 12, 72, 1222016.25, 326766.25, 4),
        (891000, 4.8, 84, 1042470.00, 151470.00, 5),
        (67500, 3, 216, 85809.38, 18309.38, 6),
        (8750, 12.5, 216, 18639.32, 9889.32, 7),
        (45000, 5, 228, 66468.75, 21468.75, 8),
        (650000, 7.5, 240, 1139531.25, 489531.25, 9),
        (325750, 6.25, 348, 621809.24, 296059.24, 10),
    ],
    ids=[
        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    ]
)

def test_equal_principle_payment_loan_calculation(driver, loan_principle_amount, interest_percentage, interest_term, expected_total_payment_amount, expected_total_interest_amount, transaction_suffix):
    loan_calculator_page = LoanCalculatorPage(driver)
    side_menu = SideMenuPage(driver)

    try:
        print("1st try - Will click on the Home option/link")
        side_menu.go_home()
        print("1st try - Clicked on the Home option/link - will click on the Loan Calculator option/link")
        side_menu.click_loan_calculator()
        print("1st try - Clicked on the Loan Calculator option/link - will verify that the Loan Calculator header is displayed")
        assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"
    except:
        time.sleep(5)
        print("2nd try - Will click on the Home option/link")
        side_menu.go_home()
        print("2nd try - Clicked on the Home option/link - will click on the Loan Calculator option/link")
        side_menu.click_loan_calculator()
        print("2nd try - Clicked on the Loan Calculator option/link - will verify that the Loan Calculator header is displayed")
        assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction(f"Perform Equal Principle Payment Loan Calculation {transaction_suffix}"):
        print(f"Will calculate the equal principle payment loan for {loan_principle_amount} with a {interest_percentage} interest percentage over a {interest_term} month term")
        total_payment, total_interest = loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"
