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
    interest_percentage = 5
    interest_term = 252
    expected_total_interest_amount = 52.71

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation1"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualPrinciplePaymentLoanCalculation1")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 850
    interest_percentage = 5
    interest_term = 240
    expected_total_interest_amount = 426.77

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation2"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualPrinciplePaymentLoanCalculation2")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 1225
    interest_percentage = 5
    interest_term = 240
    expected_total_interest_amount = 715.27

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation1"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualTotalPaymentLoanCalculation1")
            raise

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 930125
    interest_percentage = 5
    interest_term = 240
    expected_total_interest_amount = 543094.20

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation2"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))

            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformEqualTotalPaymentLoanCalculation2")
            raise

@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 85
    interest_percentage = 5
    interest_term = 240
    expected_total_interest_amount = 85.0

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation1"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformBulletPaymentLoanCalculation1")
            raise

@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 3333
    interest_percentage = 5
    interest_term = 240
    expected_total_interest_amount = 3333.0

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation2"):
        try:
            print("Will calculate the loan")
            output = float(loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term))
            print(f"Calculated the loan - will confirm it's {expected_total_interest_amount}")
            assert output == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformBulletPaymentLoanCalculation2")
            raise

