'''
11/13/26 - 63 transactions
Still need to implement mm and dm conversions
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
            print("1st try - Clicked on the conversion type option - will select the Data option")
            unit_converter_page.select_conversion_type_value("Data")
            print("1st try - Selected the Data option - will verify that the Data option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Data", f"Expected 'Data' but got '{conversion_type}'"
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
            print("2nd try - Clicked on the conversion type option - will select the Data option")
            unit_converter_page.select_conversion_type_value("Data")
            print("2nd try - Selected the Data option - will verify that the Data option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Data", f"Expected 'Data' but got '{conversion_type}'"

@pytest.mark.parametrize(
    "test_data_from_unit, test_data_from_value, test_data_to_unit, expected_value, transaction_suffix",
    [
        ("GB", "325", "MB", "332,800","(1)"),("GB", "9.5", "MB", "9,728","(2)"),
        ("GB", "0.005", "B", "5,368,709.12","(1)"),("GB", "0.00037", "B", "397,284.47488","(2)"),
        ("GB", "6", "KB", "6,291,456","(1)"),("GB", "0.3", "KB", "314,572.8","(2)"),
        ("GB", "7796", "TB", "7.61328","(1)"),("GB", "8888.11", "TB", "8.67979","(2)"),
        ("GB", "0.004", "b", "34,359,738.368","(1)"),("GB", "0.00000555", "b", "47,674.13699","(2)"),
        ("MB", "1000", "GB", "0.97656","(1)"),("MB", "35000", "GB", "34.17969","(2)"),
        ("MB", "0.75", "B", "786,432","(1)"),("MB", "39", "B", "40,894,464","(2)"),
        ("MB", "0.06", "KB", "61.44","(1)"),("MB", "8.77", "KB", "8,980.48","(2)"),
        ("MB", "100000", "TB", "0.095367","(1)"),("MB", "2500", "TB", "0.0023842","(2)"),
        ("MB", "6666", "b", "55,918,460,928","(1)"),("MB", "0.0009", "b", "7,549.7472","(2)"),
        ("B", "963258742", "GB", "0.8971","(1)"),("B", "5555555555", "GB", "5.17401","(2)"),
        ("B", "159357", "MB", "0.15197","(1)"),("B", "8500000", "MB", "8.10623","(2)"),
        ("B", "250", "KB", "0.24414","(1)"),("B", "450000", "KB", "439.45313","(2)"),
        ("B", "125000000000", "TB", "0.11369","(1)"),("B", "85000000", "TB", "0.000077307","(2)"),
        ("B", "23", "b", "184","(1)"),("B", "250.999", "b", "2,007.992","(2)"),
        ("KB", "850000", "GB", "0.81062","(1)"),("KB", "33333333", "GB", "31.78914","(2)"),
        ("KB", "325000", "MB", "317.38281","(1)"),("KB", "0.999", "MB", "0.00097559","(2)"),
        ("KB", "611", "B", "625,664","(1)"),("KB", "0.71", "B", "727.04","(2)"),
        ("KB", "2224843", "TB", "0.002072","(1)"),("KB", "5000000000", "TB", "4.65661","(2)"),
        ("KB", "842", "b", "6,897,664","(1)"),("KB", "0.005", "b", "40.96","(2)"),
        ("TB", "100", "GB", "102,400","(1)"),("TB", "0.25", "GB", "256","(2)"),
        ("TB", "525", "MB", "550,502,400","(1)"),("TB", "0.88", "MB", "922,746.88","(2)"),
        ("TB", "0.003", "B", "3,298,534,883.328","(1)"),("TB", "0.000003", "B", "3,298,534.88333","(2)"),
        ("TB", "0.000002", "KB", "2,147.48365","(1)"),("TB", "0.0005", "KB", "536,870.912","(2)"),
        ("TB", "0.000006", "b", "52,776,558.13325","(1)"),("TB", "0.0009", "b", "7,916,483,719.9872","(2)"),
        ("b", "20000000", "GB", "0.0023283","(1)"),("b", "888888888", "GB", "0.10348","(2)"),
        ("b", "645321", "MB", "0.076928","(1)"),("b", "10000000", "MB", "1.19209","(2)"),
        ("b", "1250", "B", "156.25","(1)"),("b", "22222", "B", "2,777.75","(2)"),
        ("b", "1000055", "KB", "122.077026","(1)"),("b", "235894", "KB", "28.79565","(2)"),
        ("b", "10000000000", "TB", "0.0011369","(1)"),("b", "525000000", "TB", "0.000059686","(2)"),
    ],
    ids=[
        "GB_to_MB(1)","GB_to_MB(2)",
        "GB_to_B(1)","GB_to_B(2)",
        "GB_to_KB(1)","GB_to_KB(2)",
        "GB_to_TB(1)","GB_to_TB(2)",
        "GB_to_b(1)","GB_to_b(2)",
        "MB_to_GB(1)","MB_to_GB(2)",
        "MB_to_B(1)","MB_to_B(2)",
        "MB_to_KB(1)","MB_to_KB(2)",
        "MB_to_TB(1)","MB_to_TB(2)",
        "MB_to_b(1)","MB_to_b(2)",
        "B_to_GB(1)","B_to_GB(2)",
        "B_to_MB(1)","B_to_MB(2)",
        "B_to_KB(1)","B_to_KB(2)",
        "B_to_TB(1)","B_to_TB(2)",
        "B_to_b(1)","B_to_b(2)",
        "KB_to_GB(1)","KB_to_GB(2)",
        "KB_to_MB(1)","KB_to_MB(2)",
        "KB_to_B(1)","KB_to_B(2)",
        "KB_to_TB(1)","KB_to_TB(2)",
        "KB_to_b(1)","KB_to_b(2)",
        "TB_to_GB(1)","TB_to_GB(2)",
        "TB_to_MB(1)","TB_to_MB(2)",
        "TB_to_B(1)","TB_to_B(2)",
        "TB_to_KB(1)","TB_to_KB(2)",
        "TB_to_b(1)","TB_to_b(2)",
        "b_to_GB(1)","b_to_GB(2)",
        "b_to_MB(1)","b_to_MB(2)",
        "b_to_B(1)","b_to_B(2)",
        "b_to_KB(1)","b_to_KB(2)",
        "b_to_TB(1)","b_to_TB(2)",
    ]
)

def test_convert_data(driver,test_data_from_unit,test_data_from_value,test_data_to_unit,expected_value, transaction_suffix):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_data_from_unit}_to_{test_data_to_unit} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_data_to_unit}")

        output = unit_converter_page.convert_data(
            test_data_from_unit,
            test_data_from_value,
            test_data_to_unit
        )
        print(f"Calculated the data conversion - will confirm it's "f"{expected_value} {test_data_to_unit}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"
