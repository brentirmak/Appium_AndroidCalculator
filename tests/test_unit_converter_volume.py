'''
11/17/26 -  61 transactions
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
            print("1st try - Clicked on the conversion type option - will select the Volume option")
            unit_converter_page.select_conversion_type_value("Volume")
            print("1st try - Selected the Volume option - will verify that the Volume option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Volume", f"Expected 'Volume' but got '{conversion_type}'"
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
            print("2nd try - Clicked on the conversion type option - will select the Volume option")
            unit_converter_page.select_conversion_type_value("Volume")
            print("2nd try - Selected the Length option - will verify that the Volume option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Volume", f"Expected 'Volume' but got '{conversion_type}'"


@pytest.mark.parametrize(
    "test_volume_from_unit, test_volume_from_value, test_volume_to_unit, expected_value, transaction_suffix",
    [
        ("L", "2", "mL", "2,000","(1)"),("L", "0.05", "mL", "50","(2)"),
        ("L", "225", "cL", "22,500","(1)"),("L", "785.66", "cL", "78,566","(2)"),
        ("L", "45.853", "dL", "458.53","(1)"),("L", "85671", "dL", "856,710","(2)"),
        ("L", "332", "hL", "3.32","(1)"),("L", "719900", "hL", "7,199","(2)"),
        ("L", "0.26", "kL", "0.00026","(1)"),("L", "88.605", "kL", "0.088605","(2)"),
        ("mL", "9000", "L", "9","(1)"),("mL", "666.403", "L", "0.6664","(2)"),
        ("mL", "75", "cL", "7.5","(1)"),("mL", "8610000", "cL", "861,000","(2)"),
        ("mL", "52.86", "dL", "0.5286","(1)"),("mL", "7", "dL", "0.07","(2)"),
        ("mL", "325000", "hL", "3.25","(1)"),("mL", "999666333", "hL", "9,996.66333","(2)"),
        ("mL", "178", "kL", "0.000178","(1)"),("mL", "2059540", "kL", "2.05954","(2)"),
        ("cL", "50000", "L", "500","(1)"),("cL", "25.25", "L", "0.2525","(2)"),
        ("cL", "666", "mL", "6,660","(1)"),("cL", "0.007", "mL", "0.07","(2)"),
        ("cL", "9123", "dL", "912.3","(1)"),("cL", "55.204", "dL", "5.5204","(2)"),
        ("cL", "3.1114", "hL", "0.00031114","(1)"),("cL", "215000", "hL", "21.5","(2)"),
        ("cL", "800000", "kL", "8","(1)"),("cL", "125000000", "kL", "1,250","(2)"),
        ("dL", "0.09", "L", "0.009","(1)"),("dL", "65000", "L", "6,500","(2)"),
        ("dL", "22.073", "mL", "2,207.3","(1)"),("dL", "555", "mL", "55,500","(2)"),
        ("dL", "9630", "cL", "96,300","(1)"),("dL", "77.250", "cL", "772.5","(2)"),
        ("dL", "0.2", "hL", "0.0002","(1)"),("dL", "10000", "hL", "10","(2)"),
        ("dL", "768231", "kL", "76.8231","(1)"),("dL", "2500", "kL", "0.25","(2)"),
        ("hL", "95", "L", "9,500","(1)"),("hL", "0.89", "L", "89","(2)"),
        ("hL", "741", "mL", "74,100,000","(1)"),("hL", "0.305", "mL", "30,500","(2)"),
        ("hL", "0.02", "cL", "200","(1)"),("hL", "6815", "cL", "68,150,000","(2)"),
        ("hL", "0.69", "dL", "690","(1)"),("hL", "2500", "dL", "2,500,000","(2)"),
        ("hL", "777", "kL", "77.7","(1)"),("hL", "0.004", "kL", "0.0004","(2)"),
        ("kL", "10", "L", "10,000","(1)"),("kL", "3.5", "L", "3,500","(2)"),
        ("kL", "0.64", "mL", "640,000","(1)"),("kL", "4.5", "mL", "4,500,000","(2)"),
        ("kL", "0.009", "cL", "900","(1)"),("kL", "5.005", "cL", "500,500","(2)"),
        ("kL", "975", "dL", "9,750,000","(1)"),("kL", "0.0008", "dL", "8","(2)"),
        ("kL", "35", "hL", "350","(1)"),("kL", "0.6", "hL", "6","(2)"),
    ],
    ids=[
        "L_to_mL(1)","L_to_mL(2)",
        "L_to_cL(1)","L_to_cL(2)",
        "L_to_dL(1)","L_to_dL(2)",
        "L_to_hL(1)","L_to_hL(2)",
        "L_to_kL(1)","L_to_kL(2)",
        "mL_to_L(1)","mL_to_L(2)",
        "mL_to_cL(1)","mL_to_cL(2)",
        "mL_to_dL(1)","mL_to_dL(2)",
        "mL_to_hL(1)","mL_to_hL(2)",
        "mL_to_kL(1)","mL_to_kL(2)",
        "cL_to_L(1)","cL_to_L(2)",
        "cL_to_mL(1)","cL_to_mL(2)",
        "cL_to_dL(1)","cL_to_dL(2)",
        "cL_to_hL(1)","cL_to_hL(2)",
        "cL_to_kL(1)","cL_to_kL(2)",
        "dL_to_L(1)","dL_to_L(2)",
        "dL_to_mL(1)","dL_to_mL(2)",
        "dL_to_cL(1)","dL_to_cL(2)",
        "dL_to_hL(1)","dL_to_hL(2)",
        "dL_to_kL(1)","dL_to_kL(2)",
        "hL_to_L(1)","hL_to_L(2)",
        "hL_to_mL(1)","hL_to_mL(2)",
        "hL_to_cL(1)","hL_to_cL(2)",
        "hL_to_dL(1)","hL_to_dL(2)",
        "hL_to_kL(1)","hL_to_kL(2)",
        "kL_to_L(1)","kL_to_L(2)",
        "kL_to_mL(1)","kL_to_mL(2)",
        "kL_to_cL(1)","kL_to_cL(2)",
        "kL_to_dL(1)","kL_to_dL(2)",
        "kL_to_hL(1)","kL_to_hL(2)",
    ]
)

def test_convert_time(driver,test_volume_from_unit,test_volume_from_value,test_volume_to_unit,expected_value, transaction_suffix):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_volume_from_unit}_to_{test_volume_to_unit} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_volume_to_unit}")

        output = unit_converter_page.convert_volume(
            test_volume_from_unit,
            test_volume_from_value,
            test_volume_to_unit
        )
        print(f"Calculated the volume conversion - will confirm it's "f"{expected_value} {test_volume_to_unit}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"
