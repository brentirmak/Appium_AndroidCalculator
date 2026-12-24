'''
12/5/26 - 49 transactions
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
            print(
                "1st try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
            is_displayed, page_title = unit_converter_page.verify_loaded()

            assert is_displayed, "Unit Converter header is not displayed"
            assert page_title == "Unit Converter", f"Expected page title 'Unit Converter' but found '{page_title}'"

            print("1st try - Will click on the conversion type option")
            unit_converter_page.click_conversion_type_option()
            print("1st try - Clicked on the conversion type option - will select the Length option")
            unit_converter_page.select_conversion_type_value("Length")
            print("1st try - Selected the Length option - will verify that the Length option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Length", f"Expected 'Length' but got '{conversion_type}'"
        except:
            time.sleep(5)
            print("2nd try - Will click on the side menu item for Unit Converter")
            side_menu.go_unit_converter()
            print(
                "2nd try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
            is_displayed, page_title = unit_converter_page.verify_loaded()

            assert is_displayed, "Unit Converter header is not displayed"
            assert page_title == "Unit Converter", f"Expected page title 'Unit Converter' but found '{page_title}'"

            print("2nd try - Will click on the conversion type option")
            unit_converter_page.click_conversion_type_option()
            print("2nd try - Clicked on the conversion type option - will select the Length option")
            unit_converter_page.select_conversion_type_value("Length")
            print("2nd try - Selected the Length option - will verify that the Length option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Length", f"Expected 'Length' but got '{conversion_type}'"

@pytest.mark.parametrize(
    "test_length_from_unit, test_length_from_value, test_length_to_unit, expected_value, transaction_suffix",
    [
        ("km", "1.5", "cm", "150,000","(1)"),("km", "0.05", "cm", "5,000","(2)"),
        ("km", "2.9", "in", "114,173","(1)"),("km", "31", "in", "1,220,470","(2)"),
        ("km", "17.4", "m", "17,400","(1)"),("km", "0.65", "m", "650","(2)"),
        ("km", "69", "mi", "42.8746","(1)"),("km", "300", "mi", "186.4113","(2)"),
        ("km", "35", "yd", "38,276.46544","(1)"),("km", "0.25", "yd", "273.40332","(2)"),
        ("km", "0.001", "ft", "3.28084","(1)"),("km", "777", "ft", "2,549,212.59843","(2)"),
        ("km", "35", "mm", "35,000,000","(1)"),("km", "6974", "mm", "6,974,000,000","(2)"),
        ("km", "105", "dm", "1,050,000","(1)"),("km", "0.00018", "dm", "1.8","(2)"),
        ("mi", "0.65", "cm", "104,607.39236","(1)"),("mi", "1.2", "cm", "193,121.33975","(2)"),
        ("mi", "0.03", "in", "1,900.79679","(1)"),("mi", "0.0095", "in", "601.91898","(2)"),
        ("mi", "3.55", "m", "5,713.17297","(1)"),("mi", "25", "m", "40,233.61245","(2)"),
        ("mi", "1", "km", "1.60934","(1)"),("mi", "55", "km", "88.51395","(2)"),
        ("mi", "60", "yd", "105,600.03267","(1)"),("mi", "0.020", "yd", "35.20001","(2)"),
        ("mi", "0.4", "ft", "2,112.0006534","(1)"),("mi", "0.00006", "ft", "0.3168","(2)"),
        ("mi", "0.00000007", "mm", "0.11265","(1)"),("mi", "0.008", "mm", "12,874.75598","(2)"),
        ("mi", "0.02", "dm", "321.8689","(1)"),("mi", "5", "dm", "80,467.22489","(2)"),
        ("yd", "10", "cm", "914.4","(1)"),("yd", "88.3", "cm", "8,074.152","(2)"),
        ("yd", "15.6", "in", "561.59888","(1)"),("yd", "5", "in", "179.99964","(2)"),
        ("yd", "346.2", "m", "316.56528","(1)"),("yd", "40", "m", "36.576","(2)"),
        ("yd", "835", "km", "0.76352","(1)"),("yd", "395", "km", "0.36119","(2)"),
        ("yd", "967", "mi", "0.54943","(1)"),("yd", "25000", "mi", "14.20454","(2)"),
        ("yd", "2380", "ft", "7,140","(1)"),("yd", "897.543", "ft", "2,692.629","(2)"),
        ("yd", "585", "mm", "534,924","(1)"),("yd", "999.05", "mm", "913,531.32","(2)"),
    ],
    ids=[
        "km_to_cm(1)","km_to_cm(2)",
        "km_to_in(1)","km_to_in(2)",
        "km_to_m(1)","km_to_m(2)",
        "km_to_mi(1)","km_to_mi(2)",
        "km_to_yd(1)","km_to_yd(2)",
        "km_to_ft(1)","km_to_ft(2)",
        "km_to_mm(1)","km_to_mm(2)",
        "km_to_dm(1)","km_to_dm(2)",
        "mi_to_cm(1)","mi_to_cm(2)",
        "mi_to_in(1)","mi_to_in(2)",
        "mi_to_m(1)","mi_to_m(2)",
        "mi_to_km(1)","mi_to_km(2)",
        "mi_to_yd(1)","mi_to_yd(2)",
        "mi_to_ft(1)","mi_to_ft(2)",
        "mi_to_mm(1)","mi_to_mm(2)",
        "mi_to_dm(1)","mi_to_dm(2)",
        "yd_to_cm(1)","yd_to_cm(2)",
        "yd_to_in(1)","yd_to_in(2)",
        "yd_to_m(1)","yd_to_m(2)",
        "yd_to_km(1)","yd_to_km(2)",
        "yd_to_mi(1)","yd_to_mi(2)",
        "yd_to_ft(1)","yd_to_ft(2)",
        "yd_to_mm(1)","yd_to_mm(2)",
    ]
)

def test_convert_length(driver,test_length_from_unit,test_length_from_value,test_length_to_unit,expected_value, transaction_suffix):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_length_from_unit}_to_{test_length_to_unit} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_length_to_unit}")

        output = unit_converter_page.convert_length(
            test_length_from_unit,
            test_length_from_value,
            test_length_to_unit
        )
        print(f"Calculated the data conversion - will confirm it's "f"{expected_value} {test_length_to_unit}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"
