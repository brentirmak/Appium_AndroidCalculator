import pytest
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
        (8750, 12.5, 216, 18639.32, 9889.32, 1),
        (650000, 7.5, 240, 1139531.25, 489531.25, 2),
        (45000, 5, 228, 66468.75, 21468.75, 3),
        (67500, 3, 216, 85809.38, 18309.38, 4),
        (325750, 6.25, 348, 621809.24, 296059.24, 5)
    ],
)

def test_equal_principle_payment_loan_calculation(driver, loan_principle_amount, interest_percentage, interest_term, expected_total_payment_amount, expected_total_interest_amount, transaction_suffix):
    loan_calculator_page = LoanCalculatorPage(driver)
    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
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


'''
@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 8750
    interest_percentage = 12.5
    interest_term = 216
    expected_total_payment_amount = 18639.32
    expected_total_interest_amount = 9889.32

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation1"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 650000
    interest_percentage = 7.5
    interest_term = 240
    expected_total_payment_amount = 1139531.25
    expected_total_interest_amount = 489531.25

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation2"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_equal_principle_payment_loan_calculation3(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 888411
    interest_percentage = 3
    interest_term = 360
    expected_total_payment_amount = 1289306.46
    expected_total_interest_amount = 400895.46

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualPrinciplePaymentLoanCalculation3"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_principal_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 10000
    interest_percentage = 3.75
    interest_term = 288
    expected_total_payment_amount = 15180.67
    expected_total_interest_amount = 5180.67

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation1"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 3690
    interest_percentage = 7
    interest_term = 312
    expected_total_payment_amount = 8022.55
    expected_total_interest_amount = 4332.55

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation2"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_equal_total_payment_loan_calculation3(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 1780250
    interest_percentage = 12.5
    interest_term = 360
    expected_total_payment_amount = 6839948.27
    expected_total_interest_amount = 5059698.27

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformEqualTotalPaymentLoanCalculation3"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_equal_total_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation1(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 39425
    interest_percentage = 2.5
    interest_term = 336
    expected_total_payment_amount = 67022.50
    expected_total_interest_amount = 27597.50

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation1"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation2(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 897500
    interest_percentage = 12.5
    interest_term = 408
    expected_total_payment_amount = 4711875.00
    expected_total_interest_amount = 3814375.00

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation2"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"

@pytest.mark.timeout(175)
def test_perform_bullet_payment_loan_calculation3(driver):
    loan_calculator_page = LoanCalculatorPage(driver)

    loan_principle_amount = 50999
    interest_percentage = 7.25
    interest_term = 312
    expected_total_payment_amount = 147132.12
    expected_total_interest_amount = 96133.12

    side_menu = SideMenuPage(driver)
    side_menu.go_home()
    print("Will click on the side menu item for Loan Calculator")
    side_menu.click_loan_calculator()
    assert loan_calculator_page.verify_loaded(), "Loan Calculator header not found"

    with appium_transaction("PerformBulletPaymentLoanCalculation3"):
        print("Will calculate the loan")
        total_payment, total_interest = loan_calculator_page.calculate_bullet_payment_repayment_loan(loan_principle_amount, interest_percentage, interest_term)

        total_payment = float(total_payment)
        total_interest = float(total_interest)

        print(f"Calculated the total loan payment - will confirm it's {expected_total_payment_amount}")
        assert total_payment == expected_total_payment_amount, f"Expected {expected_total_payment_amount} but got {total_payment}"
        print(f"Calculated the total loan interest - will confirm it's {expected_total_interest_amount}")
        assert total_interest == expected_total_interest_amount, f"Expected {expected_total_interest_amount} but got {total_interest}"
'''