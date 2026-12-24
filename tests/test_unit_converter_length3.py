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
        ("ft", "1.5", "cm", "45.72","(1)"),("ft", "6252", "cm", "190,560.96","(2)"),
        ("ft", "11", "in", "131.99974","(1)"),("ft", "68.25", "in", "818.99836","(2)"),
        ("ft", "5", "m", "1.524","(1)"),("ft", "666", "m", "202.9968","(2)"),
        ("ft", "88.22", "km", "0.026889","(1)"),("ft", "1000", "km", "0.3048","(2)"),
        ("ft", "88.22", "mi", "0.016708","(1)"),("ft", "125000", "mi", "23.67424","(2)"),
        ("ft", "444", "yd", "148","(1)"),("ft", "329", "yd", "109.66667","(2)"),
        ("ft", "0.006", "mm", "1.8288","(1)"),("ft", "0.089", "mm", "27.1272","(2)"),
        ("ft", "174", "dm", "530.352","(1)"),("ft", "31115", "dm", "94,838.52","(2)"),
        ("mm", "55", "cm", "5.5","(1)"),("mm", "123456", "cm", "12,345.6","(2)"),
        ("mm", "88014", "in", "3,465.11118","(1)"),("mm", "375", "in", "14.76375","(2)"),
        ("mm", "852", "m", "0.852","(1)"),("mm", "789000000", "m", "789,000","(2)"),
        ("mm", "258000", "km", "0.258","(1)"),("mm", "666666", "km", "0.66667","(2)"),
        ("mm", "365", "mi", "0.0002268","(1)"),("mm", "772233", "mi", "0.47984","(2)"),
        ("mm", "99999", "yd", "109.36024","(1)"),("mm", "555555", "yd", "607.56234","(2)"),
        ("mm", "250", "ft", "0.82021","(1)"),("mm", "0.1", "ft", "0.00032808","(2)"),
        ("mm", "600", "dm", "6","(1)"),("mm", "1285", "dm", "12.85","(2)"),
        ("dm", "35", "cm", "350","(1)"),("dm", "0.25", "cm", "2.5","(2)"),
        ("dm", "44", "in", "173.228","(1)"),("dm", "8.679", "in", "34.16922","(2)"),
        ("dm", "335", "m", "33.5","(1)"),("dm", "10000", "m", "1,000","(2)"),
        ("dm", "655", "km", "0.0655","(1)"),("dm", "88888", "km", "8.8888","(2)"),
        ("dm", "56565", "mi", "3.51479","(1)"),("dm", "2000", "mi", "0.12427","(2)"),
        ("dm", "0.83", "yd", "0.09077","(1)"),("dm", "24242", "yd", "2,651.13736","(2)"),
        ("dm", "724", "ft", "237.53281","(1)"),("dm", "33", "ft", "10.82677","(2)"),
        ("dm", "855", "mm", "85,500","(1)"),("dm", "472836", "mm", "47,283,600","(2)"),
    ],
    ids=[
        "cm_to_in(1)","cm_to_in(2)",
        "ft_to_in(1)","ft_to_in(2)",
        "ft_to_m(1)","ft_to_m(2)",
        "ft_to_km(1)","ft_to_km(2)",
        "ft_to_mi(1)","ft_to_mi(2)",
        "ft_to_yd(1)","ft_to_yd(2)",
        "ft_to_mm(1)","ft_to_mm(2)",
        "ft_to_dm(1)","ft_to_dm(2)",
        "mm_to_cm(1)","mm_to_cm(2)",
        "mm_to_in(1)","mm_to_in(2)",
        "mm_to_m(1)","mm_to_m(2)",
        "mm_to_km(1)","mm_to_km(2)",
        "mm_to_mi(1)","mm_to_mi(2)",
        "mm_to_yd(1)","mm_to_yd(2)",
        "mm_to_ft(1)","mm_to_ft(2)",
        "mm_to_dm(1)","mm_to_dm(2)",
        "dm_to_cm(1)","dm_to_cm(2)",
        "dm_to_in(1)","dm_to_in(2)",
        "dm_to_m(1)","dm_to_m(2)",
        "dm_to_km(1)","dm_to_km(2)",
        "dm_to_mi(1)","dm_to_mi(2)",
        "dm_to_yd(1)","dm_to_yd(2)",
        "dm_to_ft(1)","dm_to_ft(2)",
        "dm_to_mm(1)","dm_to_mm(2)",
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

