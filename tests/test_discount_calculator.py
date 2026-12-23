import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.discount_calculator_page import DiscountCalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_discount_calculator(driver):
    side_menu = SideMenuPage(driver)
    discount_calculator_page = DiscountCalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Discount Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        print("Will click on the Discount Calculator option")
        side_menu.click_discount_calculator()
        print("Clicked on the Discount Calculator option")

        is_displayed, page_title = discount_calculator_page.verify_loaded()

        assert is_displayed, "Discount header is not displayed"
        assert page_title == "Discount", f"Expected page title 'Discount' but found '{page_title}'"

@pytest.mark.parametrize(
    "tax_value, original_price, discount_percentage, expected_amount_saved, expected_tax, expected_final_price, transaction_suffix",
    [
        (15, 100, 5, 5.0, 14.25, 109.25, 1),
        (20, 475, 18, 85.50, 77.90, 467.40, 2),
    ],
    ids=[
        "1",
        "2",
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
        amount_saved, tax, price = output
        assert float(amount_saved) == expected_amount_saved, f"Expected {expected_amount_saved} but got {amount_saved}"
        assert float(tax) == expected_tax, f"Expected {expected_tax} but got {tax}"
        assert float(price) == expected_final_price, f"Expected {expected_final_price} but got {price}"
