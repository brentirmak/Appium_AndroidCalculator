'''
11/15/26 - 61 transactions
'''

import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.unit_converter_page import UnitConverterPage
from utils.helpers import appium_transaction
import time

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
            print("1st try - Will click on the side menu item for Unit Converter")
            side_menu.go_unit_converter()
            print("1st try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
            is_displayed, page_title = unit_converter_page.verify_loaded()

            assert is_displayed, "Unit Converter header is not displayed"
            assert page_title == "Unit Converter", f"Expected page title 'Unit Converter' but found '{page_title}'"

            print("1st try - Will click on the conversion type option")
            unit_converter_page.click_conversion_type_option()
            print("1st try - Clicked on the conversion type option - will select the Area option")
            unit_converter_page.select_conversion_type_value("Area")
            print("1st try - Selected the Area option - will verify that the Area option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Area", f"Expected 'Area' but got '{conversion_type}'"
        except:
            time.sleep(5)
            print("2nd try - Will click on the side menu item for Unit Converter")
            side_menu.go_unit_converter()
            print("2nd try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
            is_displayed, page_title = unit_converter_page.verify_loaded()

            assert is_displayed, "Unit Converter header is not displayed"
            assert page_title == "Unit Converter", f"Expected page title 'Unit Converter' but found '{page_title}'"

            print("2nd try - Will click on the conversion type option")
            unit_converter_page.click_conversion_type_option()
            print("2nd try - Clicked on the conversion type option - will select the Area option")
            unit_converter_page.select_conversion_type_value("Area")
            print("2nd try - Selected the Area option - will verify that the Area option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Area", f"Expected 'Area' but got '{conversion_type}'"

@pytest.mark.parametrize(
    "test_data_area_from_unit, test_data_area_from_value, test_data_area_to_value, expected_value, transaction_suffix",
    [
        ("m²", "200", "in²", "310,000","(1)"),("m²", "0.25", "in²", "387.5","(2)"),
        ("m²", "867", "ft²", "9,332.31033","(1)"),("m²", "0.35", "ft²", "3.76737","(2)"),
        ("m²", "9000000", "mi²", "3.47492","(1)"),("m²", "6650", "mi²", "0.0025676","(2)"),
        ("m²", "20", "yd²", "23.9198","(1)"),("m²", "68145", "yd²", "81,500.74171","(2)"),
        ("m²", "0.49", "mm²", "490,000","(1)"),("m²", "850", "mm²", "850,000,000","(2)"),
        ("in²", "3600", "m²", "2.32258","(1)"),("in²", "99.75", "m²", "0.064355","(2)"),
        ("in²", "367.11", "ft²", "2.54938","(1)"),("in²", "8500", "ft²", "59.027896","(2)"),
        ("in²", "777111200", "mi²", "0.19358","(1)"),("in²", "10000000000", "mi²", "2.49098","(2)"),
        ("in²", "500", "yd²", "0.3858","(1)"),("in²", "4630", "yd²", "3.57254","(2)"),
        ("in²", "2.7", "mm²", "1,741.93548","(1)"),("in²", "133", "mm²", "85,806.45161","(2)"),
        ("ft²", "5", "m²", "0.46452","(1)"),("ft²", "29834", "m²", "2,771.6693","(2)"),
        ("ft²", "0.81", "in²", "116.63977","(1)"),("ft²", "66", "in²", "9,503.98099","(2)"),
        ("ft²", "1004400", "mi²", "0.036028","(1)"),("ft²", "33000000", "mi²", "1.18371","(2)"),
        ("ft²", "0.68", "yd²", "0.075556","(1)"),("ft²", "324", "yd²", "36","(2)"),
        ("ft²", "2.5", "mm²", "232,257.6","(1)"),("ft²", "0.07", "mm²", "6,503.2128","(2)"),
        ("mi²", "0.005", "m²", "12,949.94055","(1)"),("mi²", "0.0008", "m²", "2,071.99049","(2)"),
        ("mi²", "0.000001", "in²", "4,014.48157","(1)"),("mi²", "0.000000008", "in²", "32.11585","(2)"),
        ("mi²", "0.01", "ft²", "278,784","(1)"),("mi²", "2", "ft²", "55,756,799.99923","(2)"),
        ("mi²", "0.009", "yd²", "27,878.4","(1)"),("mi²", "9.2", "yd²", "28,497,919.9996","(2)"),
        ("mi²", "0.00002", "mm²", "51,799,762.206","(1)"),("mi²", "0.0000006", "mm²", "1,553,992.86618","(2)"),
        ("yd²", "35", "m²", "29.26446","(1)"),("yd²", "99.005", "m²", "82.78079","(2)"),
        ("yd²", "3", "in²", "3,887.99222","(1)"),("yd²", "88.66", "in²", "114,903.13019","(2)"),
        ("yd²", "420", "ft²", "3,780","(1)"),("yd²", "201689", "ft²", "1,815,201","(2)"),
        ("yd²", "7500000", "mi²", "2.42123","(1)"),("yd²", "825000", "mi²", "0.26634","(2)"),
        ("yd²", "100", "mm²", "83,612,736","(1)"),("yd²", "0.004", "mm²", "3,344.50944","(2)"),
        ("mm²", "6500", "m²", "0.0065","(1)"),("mm²", "2257500", "m²", "2.2575","(2)"),
        ("mm²", "85", "in²", "0.13175","(1)"),("mm²", "777000", "in²", "1,204.35","(2)"),
        ("mm²", "130055", "ft²", "1.3999","(1)"),("mm²", "47000000", "ft²", "505.90379","(2)"),
        ("mm²", "1000000000", "mi²", "0.0003861","(1)"),("mm²", "525000000000", "mi²", "0.2027","(2)"),
        ("mm²", "99550", "yd²", "0.11906","(1)"),("mm²", "4447770", "yd²", "5.31949","(2)"),
    ],
    ids=[
        "m²_to_in²(1)","m²_to_in²(2)",
        "m²_to_ft²(1)","m²_to_ft²(2)",
        "m²_to_mi²(1)","m²_to_mi²(2)",
        "m²_to_yd²(1)","m²_to_yd²(2)",
        "m²_to_mm²(1)","m²_to_mm²(2)",
        "in²_to_m²(1)","in²_to_m²(2)",
        "in²_to_ft²(1)","in²_to_ft²(2)",
        "in²_to_mi²(1)","in²_to_mi²(2)",
        "in²_to_yd²(1)","in²_to_yd²(2)",
        "in²_to_mm²(1)","in²_to_mm²(2)",
        "ft²_to_m²(1)","ft²_to_m²(2)",
        "ft²_to_in²(1)","ft²_to_in²(2)",
        "ft²_to_mi²(1)","ft²_to_mi²(2)",
        "ft²_to_yd²(1)","ft²_to_yd²(2)",
        "ft²_to_mm²(1)","ft²_to_mm²(2)",
        "mi²_to_m²(1)","mi²_to_m²(2)",
        "mi²_to_in²(1)","mi²_to_in²(2)",
        "mi²_to_ft²(1)","mi²_to_ft²(2)",
        "mi²_to_yd²(1)","mi²_to_yd²(2)",
        "mi²_to_mm²(1)","mi²_to_mm²(2)",
        "yd²_to_m²(1)","yd²_to_m²(2)",
        "yd²_to_in²(1)","yd²_to_in²(2)",
        "yd²_to_ft²(1)","yd²_to_ft²(2)",
        "yd²_to_mi²(1)","yd²_to_mi²(2)",
        "yd²_to_mm²(1)","yd²_to_mm²(2)",
        "mm²_to_m²(1)","mm²_to_m²(2)",
        "mm²_to_in²(1)","mm²_to_in²(2)",
        "mm²_to_ft²(1)","mm²_to_ft²(2)",
        "mm²_to_mi²(1)","mm²_to_mi²(2)",
        "mm²_to_yd²(1)","mm²_to_yd²(2)",
    ]
)

@pytest.mark.timeout(175)
def test_convert_area(driver,test_data_area_from_unit,test_data_area_from_value,test_data_area_to_value,expected_value, transaction_suffix):

    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_data_area_from_unit}_to_{test_data_area_to_value} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_data_area_to_value}")

        output = unit_converter_page.convert_area(
            test_data_area_from_unit,
            test_data_area_from_value,
            test_data_area_to_value
        )
        print(f"Calculated the area - will confirm it's "f"{expected_value} {test_data_area_to_value}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"

