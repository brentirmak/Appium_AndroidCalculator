import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.discount_calculator_page import DiscountCalculatorPage
from utils.helpers import appium_transaction
import time

@pytest.mark.timeout(300)
def test_access_discount_calculator(driver):
    side_menu = SideMenuPage(driver)
    discount_calculator_page = DiscountCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Discount Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        try:
            print("1st try - Will click on the Discount Calculator option")
            side_menu.click_discount_calculator()
            print("1st try - Clicked on the Discount Calculator option")

            is_displayed, page_title = discount_calculator_page.verify_loaded()

            assert is_displayed, "Discount header is not displayed"
            assert page_title == "Discount", f"Expected page title 'Discount' but found '{page_title}'"
        except:
            time.sleep(5)
            print("2nd try - Will click on the Discount Calculator option")
            side_menu.click_discount_calculator()
            print("2nd try - Clicked on the Discount Calculator option")

            is_displayed, page_title = discount_calculator_page.verify_loaded()

            assert is_displayed, "Discount header is not displayed"
            assert page_title == "Discount", f"Expected page title 'Discount' but found '{page_title}'"

def to_float(text):
    """Convert a displayed amount such as '27,500.00' to a float."""
    return float(text.replace(",", "").strip())

@pytest.mark.parametrize(
    "tax_value, original_price, discount_percentage, expected_amount_saved, expected_tax, expected_final_price, transaction_suffix",
    [
        (15, 100, 5, 5.0, 14.25, 109.25, 1),
        (20, 475, 18, 85.50, 77.90, 467.40, 2),
        (3, 275000, 10, 27500.00, 7425.00, 254925.00, 3),
        (6, 225000, 4, 9000.00, 12960.00, 228960.00, 4),
        (1.25, 37425, 8, 2994.00, 430.39, 34861.39, 5),
        (6.2, 100000, 8.5, 8500.00, 5673.00, 97173.00, 6),
        (4.05, 850000, 3.9, 33150.00, 33082.43, 849932.43, 7),
        (12.5, 1450375, 5.5, 79770.63, 171325.55, 1541929.92, 8),
        (3, 3200, 18, 576.00, 78.72, 2702.72, 9),
        (8.8, 77000, 9.85, 7584.50, 6108.56, 75524.06, 10),
    ],
    ids=[
        "1","2","3","4","5","6","7","8","9","10"
    ]
)

def test_perform_discount_calculation(driver,tax_value,original_price,discount_percentage,expected_amount_saved,expected_tax,expected_final_price,transaction_suffix):
    discount_calculator_page = DiscountCalculatorPage(driver)

    with appium_transaction(f"Perform Discount Calculation {transaction_suffix}"):
        try:
            print("Clearing previous input on the Discount Page")
            discount_calculator_page.clear_entries()
        except:
            print("No previous entries were seen hence there's no option to clear previous input")
        print("Cleared previous input on the Discount Page")
        assert discount_calculator_page.verify_loaded(), "Discount header not found"
        print("Verify Discount Page loaded properly")

        print("Will calculate the amount saved, tax and final price using the calculator")
        print(f"The input values are: Tax: {tax_value}, Original Price: {original_price}, Discount: {discount_percentage}")
        output = discount_calculator_page.calculate_discount(tax_value, original_price, discount_percentage)
        print("Calculated the amount saved, tax and final price using the calculator")
        print(f"Will confirm the values are {expected_amount_saved}, {expected_tax}, {expected_final_price}")

        amount_saved, tax, price = (to_float(value) for value in output)

        assert amount_saved == expected_amount_saved, f"Amount saved: expected {expected_amount_saved} but got {amount_saved}"
        assert tax == expected_tax, f"Tax: expected {expected_tax} but got {tax}"
        assert price == expected_final_price, f"Final price: expected {expected_final_price} but got {price}"
        print("Confirmed the amount saved, tax and final price")
