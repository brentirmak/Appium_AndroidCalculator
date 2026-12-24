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
            print("1st try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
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
            print("2nd try - Clicked on the side menu item for Unit Converter - will verify that the Unit Converter page is displayed")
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
        ("cm", "400", "in", "157.48","(1)"),("cm", "312475", "in", "123,021.4075","(2)"),
        ("cm", "100", "m", "1","(1)"),("cm", "85000", "m", "850","(2)"),
        ("cm", "125750", "km", "1.2575","(1)"),("cm", "2695720", "km", "26.9572","(2)"),
        ("cm", "247508", "mi", "1.53794","(1)"),("cm", "3850000", "mi", "23.92278","(2)"),
        ("cm", "395", "yd", "4.31977","(1)"),("cm", "575", "yd", "6.28828","(2)"),
        ("cm", "2", "ft", "0.065617","(1)"),("cm", "375.25", "ft", "12.31135","(2)"),
        ("cm", "7.9", "mm", "79","(1)"),("cm", "666.25", "mm", "6,662.5","(2)"),
        ("cm", "288", "dm", "28.8","(1)"),("cm", "888931", "dm", "88,893.1","(2)"),
        ("in", "1", "cm", "2.54001","(1)"),("in", "2.905", "cm", "7.37871","(2)"),
        ("in", "985.12", "m", "25.022098","(1)"),("in", "695.25", "m", "17.65939","(2)"),
        ("in", "68942", "km", "1.75113","(1)"),("in", "17500000", "km", "444.50089","(2)"),
        ("in", "214683", "mi", "3.38831","(1)"),("in", "360", "mi", "0.0056818","(2)"),
        ("in", "654", "yd", "18.1667","(1)"),("in", "1000", "yd", "27.77783","(2)"),
        ("in", "555", "ft", "46.25009","(1)"),("in", "0.77", "ft", "0.064167","(2)"),
        ("in", "0.4", "mm", "10.16002","(1)"),("in", "2028", "mm", "51,511.30302","(2)"),
        ("in", "288", "dm", "73.15215","(1)"),("in", "35", "dm", "8.89002","(2)"),
        ("m", "2", "cm", "200","(1)"),("m", "333.99", "cm", "33,399","(2)"),
        ("m", "20", "in", "787.4","(1)"),("m", "0.85", "in", "33.4645","(2)"),
        ("m", "8900", "km", "8.9","(1)"),("m", "740.55", "km", "0.74055","(2)"),
        ("m", "317064", "mi", "197.014375","(1)"),("m", "194250", "mi", "120.70132","(2)"),
        ("m", "95", "yd", "103.89326","(1)"),("m", "250", "yd", "273.40332","(2)"),
        ("m", "391", "ft", "1,282.8084","(1)"),("m", "1500", "ft", "4,921.25984","(2)"),
        ("m", "2.03", "mm", "2,030","(1)"),("m", "888", "mm", "888,000","(2)"),
        ("m", "2.005", "dm", "20.05","(1)"),("m", "55.88", "dm", "558.8","(2)"),
    ],
    ids=[
        "cm_to_in(1)","cm_to_in(2)",
        "cm_to_m(1)","cm_to_m(2)",
        "cm_to_km(1)","cm_to_km(2)",
        "cm_to_mi(1)","cm_to_mi(2)",
        "cm_to_yd(1)","cm_to_yd(2)",
        "cm_to_ft(1)","cm_to_ft(2)",
        "cm_to_mm(1)","cm_to_mm(2)",
        "cm_to_dm(1)","cm_to_dm(2)",
        "in_to_cm(1)","in_to_cm(2)",
        "in_to_m(1)","in_to_m(2)",
        "in_to_km(1)","in_to_km(2)",
        "in_to_mi(1)","in_to_mi(2)",
        "in_to_yd(1)","in_to_yd(2)",
        "in_to_ft(1)","in_to_ft(2)",
        "in_to_mm(1)","in_to_mm(2)",
        "in_to_dm(1)","in_to_dm(2)",
        "m_to_cm(1)","m_to_cm(2)",
        "m_to_in(1)","m_to_in(2)",
        "m_to_km(1)","m_to_km(2)",
        "m_to_mi(1)","m_to_mi(2)",
        "m_to_yd(1)","m_to_yd(2)",
        "m_to_ft(1)","m_to_ft(2)",
        "m_to_mm(1)","m_to_mm(2)",
        "m_to_dm(1)","m_to_dm(2)",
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
