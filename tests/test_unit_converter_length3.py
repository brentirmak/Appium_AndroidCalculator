'''
12/3/26 - 73 transactions
Still need to implement mm and dm conversions
'''

import pytest
import time
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.unit_converter_page import UnitConverterPage
from utils.helpers import appium_transaction, capture_error_snapshot


@pytest.mark.timeout(300)
def test_access_unit_converter(driver):
    side_menu = SideMenuPage(driver)
    unit_converter_page = UnitConverterPage(driver)
    home = HomePage(driver)

    with appium_transaction("Access Unit Converter"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")
        try:
            print("Will click on the side menu item for Unit Converter")
            side_menu.go_unit_converter()
            is_displayed, page_title = unit_converter_page.verify_loaded()

            assert is_displayed, "Unit Converter header is not displayed"
            assert page_title == "Unit Converter", f"Expected page title 'Unit Converter' but found '{page_title}'"

            unit_converter_page.click_conversion_type_option()
            unit_converter_page.select_conversion_type_value("Length")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Length", f"Expected 'Length' but got '{conversion_type}'"
        except Exception:
            capture_error_snapshot(driver, "AccessUnitConverter")
            raise

############################################################################################
# FT
############################################################################################

@pytest.mark.timeout(175)
def test_perform_ft_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("ft", "1.5", "cm")
            print("Calculated the length - will confirm it's 45.72 cm(s)")
            assert output == "45.72", f"Expected 45.72 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToCmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("ft", "6252", "cm")
            print("Calculated the length - will confirm it's 190,560.96 cm(s)")
            assert output == "190,560.96", f"Expected 190,560.96 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToCmConversion2")
            raise
