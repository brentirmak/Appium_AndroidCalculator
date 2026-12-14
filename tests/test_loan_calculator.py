import pytest
import time
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.loan_calculator_page import LoanCalculatorPage
from utils.helpers import appium_transaction, capture_error_snapshot

@pytest.mark.timeout(300)
def test_access_loan_calculator(driver):
    side_menu = SideMenuPage(driver)
    loan_calculator_page = LoanCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Loan Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")
        try:
            print("Will click on the side menu item for Loan Calculator")
            side_menu.click_loan_calculator()
            is_displayed, page_title = loan_calculator_page.verify_loaded()

            assert is_displayed, "Loan header is not displayed"
            assert page_title == "Loan", f"Expected page title 'Loan' but found '{page_title}'"
        except Exception:
            capture_error_snapshot(driver, "AccessLoanCalculator")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)
    loan_principle_amount = 100
    expected_total_interest_amount = 50.21

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation1"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualPrinciplePaymentLoanCalculation1")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 850
    expected_total_interest_amount = 426.77

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation2"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualPrinciplePaymentLoanCalculation2")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 1225
    expected_total_interest_amount = 715.27

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation1"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualTotalPaymentLoanCalculation1")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 930125
    expected_total_interest_amount = 543094.20

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation2"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount))

            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualTotalPaymentLoanCalculation2")
            raise
'''
@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation(driver):
    loan_calculator_page = LoanCalculatorPage(driver)
    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation"):
        try:
            print("Will calculate the loan")
            output = loan_calculator_page.calculate_bullet_payment_repayment_loan()
            print("Calculated the loan - will confirm it's 100.00")
            assert output == "100.00", f"Expected 100.00 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformBulletPaymentLoanCalculation")
            raise
'''
