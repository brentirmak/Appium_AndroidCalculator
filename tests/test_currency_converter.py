'''
11/11/26 - 10 tests
'''
import pytest
import time
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.currency_converter_page import CurrencyConverterPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_currency_converter(driver):
    side_menu = SideMenuPage(driver)
    currency_converter_page = CurrencyConverterPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Currency Converter"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        print("Will click on the side menu item for Currency Converter")
        side_menu.click_currency_converter()
        is_displayed, page_title = currency_converter_page.verify_loaded()

        assert is_displayed, "Currency Converter header is not displayed"
        assert page_title == "Currency Converter", f"Expected page title 'Currency Converter' but found '{page_title}'"

@pytest.mark.parametrize(
    "test_currency_from, test_currency_from_value, test_currency_to, expected_range1, expected_range2, transaction_suffix",
    [
        ("USD", "100", "JPY", "15000", "16500", "1"),
        ("GBP", "100", "TRY", "6000", "7500", "2"),
        ("USD", "395", "GBP", "280", "320", "3"),
        ("EUR", "100", "MXN", "1900", "2700", "4"),
        ("CAD", "765", "AUD", "750", "850", "5"),
        ("COP", "325985", "INR", "8250", "12000", "6"),
        ("KRW", "95280", "USD", "65", "75", "7"),
        ("HKD", "275", "JPY", "4750", "6000", "8"),
        ("TRY", "663311", "EUR", "11500", "12500", "9"),
        ("BGN", "10000", "EGP", "295000", "310000", "10"),
        ("VND", "95000", "JMD", "550", "600", "11"),
        ("BGN", "32500", "SGD", "23750", "25250", "12"),
        ("ILS", "33333", "UYU", "435000", "465000", "13"),
        ("SEK", "8725000", "PLN", "3350000", "3500000", "14"),
        ("PHP", "95000", "EGP", "76000", "78500", "15"),
    ],
    ids=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
)

@pytest.mark.timeout(175)
def test_perform_currency_conversion(driver, test_currency_from, test_currency_from_value, test_currency_to, expected_range1, expected_range2, transaction_suffix):
    currency_converter_page = CurrencyConverterPage(driver)

    with appium_transaction(f"Perform Currency Conversion {transaction_suffix}"):
        print(f"Will calculate {test_currency_from} to {test_currency_to}")
        output = currency_converter_page.convert_currency(test_currency_from, test_currency_from_value, test_currency_to)

        output_value = float(output.replace(",", ""))

        print(f"Calculated the {test_currency_from} conversion - will confirm it's between {expected_range1} and {expected_range2} {test_currency_to}")
        assert float(expected_range1) <= output_value <= float(expected_range2), (
            f"Expected value between {expected_range1} and {expected_range2} but got {output_value}"
        )
