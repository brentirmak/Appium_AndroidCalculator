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
        (39425, 2.5, 336, 67022.50, 27597.50, 1),
        (897500, 12.5, 408, 4711875.00, 3814375.00, 2),
        (245000, 8.2, 84, 385630.00, 140630.00, 3),
        (895000, 4.25, 144, 1351450.00, 456450.00, 4),
        (1000000, 9.5, 240, 2900000.00, 1900000.00, 5),
        (5000000, 12, 360, 23000000.00, 18000000.00, 6),
        (10500, 4.80, 36, 12012.00, 1512.00, 7),
        (3399850, 1.8, 24, 3522244.60, 122394.60, 8),
        (550000, 3.3, 12, 568150.00, 18150.00, 9),
        (999000, 5, 84, 1348650.00, 349650.00, 10),
    ],
    ids=[
        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    ]
)

def test_bullet_payment_loan_calculation(driver, loan_principle_amount, interest_percentage, interest_term, expected_total_payment_amount, expected_total_interest_amount, transaction_suffix):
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

    with appium_transaction(f"Perform Bullet Payment Loan Calculation {transaction_suffix}"):
        print(f"Will calculate the bullet payment loan for {loan_principle_amount} with a {interest_percentage} interest percentage over a {interest_term} month term")
        total_payment, total_interest = loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"
