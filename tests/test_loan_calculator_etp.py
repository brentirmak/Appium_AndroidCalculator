import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.loan_calculator_page import LoanCalculatorPage
from utils.helpers import appium_transaction
import time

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
        (8750, 3.75, 288, 13283.08, 4533.08, 1),
        (3690, 7, 312, 8022.55, 4332.55, 2),
        (1780250, 12.5, 360, 6839948.27, 5059698.27, 3),
        (25000, 3.8, 24, 26001.58, 1001.58, 4),
        (145000, 3.5, 12, 147763.64, 2763.64, 5),
        (555000, 5, 36, 598818.52, 43818.52, 6),
        (399000, 2, 72, 423750.69, 24750.69, 7),
        (399000, 4, 60, 440891.54, 41891.54, 8),
        (45250, 7, 36, 50298.79, 5048.79, 9),
        (64820, 5.2, 72, 75596.10, 10776.10, 10),
    ],
    ids=[
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    ]
)

def test_equal_total_payment_loan_calculation(driver, loan_principle_amount, interest_percentage, interest_term, expected_total_payment_amount, expected_total_interest_amount, transaction_suffix):
    loan_calculator_page = LoanCalculatorPage(driver)
    side_menu = SideMenuPage(driver)

    try:
        print("1st try - Will click on the Home option/link")
        side_menu.go_home()
        print("1st try - Clicked on the Home option/link - will click on the Loan Calculator option/link")
        side_menu.click_loan_calculator()
        print(
            "1st try - Clicked on the Loan Calculator option/link - will verify that the Loan Calculator header is displayed")
        assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"
    except:
        time.sleep(5)
        print("2nd try - Will click on the Home option/link")
        side_menu.go_home()
        print("2nd try - Clicked on the Home option/link - will click on the Loan Calculator option/link")
        side_menu.click_loan_calculator()
        print(
            "2nd try - Clicked on the Loan Calculator option/link - will verify that the Loan Calculator header is displayed")
        assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction(f"Perform Equal Total Payment Loan Calculation {transaction_suffix}"):
        print(f"Will calculate the equal principle payment loan for {loan_principle_amount} with a {interest_percentage} interest percentage over a {interest_term} month term")
        total_payment, total_interest = loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"
