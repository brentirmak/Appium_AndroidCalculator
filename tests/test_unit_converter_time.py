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
            print("1st try - Clicked on the conversion type option - will select the Time option")
            unit_converter_page.select_conversion_type_value("Time")
            print("1st try - Selected the Time option - will verify that the Time option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Time", f"Expected 'Time' but got '{conversion_type}'"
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
            print("2nd try - Clicked on the conversion type option - will select the Time option")
            unit_converter_page.select_conversion_type_value("Time")
            print("2nd try - Selected the Time option - will verify that the Time option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Time", f"Expected 'Time' but got '{conversion_type}'"

@pytest.mark.parametrize(
    "test_time_from_unit, test_time_from_value, test_time_to_unit, expected_value, transaction_suffix",
    [
        ("h", "2", "s", "7,200","(1)"),("h", "0.5", "s", "1,800","(2)"),
        ("h", "0.003", "ms", "10,800","(1)"),("h", "34920", "ms", "125,712,000,000","(2)"),
        ("h", "0.08", "µs", "288,000,000","(1)"),("h", "0.000525", "µs", "1,890,000","(2)"),
        ("h", "0.00000369", "ns", "13,284,000","(1)"),("h", "0.1", "ns", "360,000,000,000","(2)"),
        ("h", "0.1", "m", "6","(1)"),("h", "3.78", "m", "226.8","(2)"),
        ("s", "35000", "h", "9.72222","(1)"),("s", "1000000", "h", "277.77778","(2)"),
        ("s", "3.85", "ms", "3,850","(1)"),("s", "502.97", "ms", "502,970","(2)"),
        ("s", "9625", "µs", "9,625,000,000","(1)"),("s", "0.0005", "µs", "500","(2)"),
        ("s", "0.080", "ns", "80,000,000","(1)"),("s", "0.00000125", "ns", "1,250","(2)"),
        ("s", "3600", "m", "60","(1)"),("s", "250000", "m", "4,166.66667","(2)"),
        ("ms", "250000", "h", "0.069444","(1)"),("ms", "100000000", "h", "27.77778","(2)"),
        ("ms", "450", "s", "0.45","(1)"),("ms", "35298", "s", "35.298","(2)"),
        ("ms", "20", "µs", "20,000","(1)"),("ms", "0.323", "µs", "323","(2)"),
        ("ms", "637", "ns", "637,000,000","(1)"),("ms", "2585", "ns", "2,585,000,000","(2)"),
        ("ms", "825", "m", "0.01375","(1)"),("ms", "92226", "m", "1.5371","(2)"),
        ("µs", "55000000", "h", "0.015278","(1)"),("µs", "888777666", "h", "0.24688","(2)"),
        ("µs", "200000", "s", "0.2","(1)"),("µs", "745", "s", "0.000745","(2)"),
        ("µs", "623", "ms", "0.623","(1)"),("µs", "250000", "ms", "250","(2)"),
        ("µs", "1250", "ns", "1,250,000","(1)"),("µs", "999", "ns", "999,000","(2)"),
        ("µs", "1000000", "m", "0.016667","(1)"),("µs", "250000000", "m", "4.16667","(2)"),
        ("ns", "252525252", "h", "0.000070146","(1)"),("ns", "9999999999", "h", "0.0027778","(2)"),
        ("ns", "209347", "s", "0.00020935","(1)"),("ns", "7525950", "s", "0.007526","(2)"),
        ("ns", "666666", "ms", "0.66667","(1)"),("ns", "8500000", "ms", "8.5","(2)"),
        ("ns", "12", "µs", "0.012","(1)"),("ns", "555890", "µs", "555.89","(2)"),
        ("ns", "6334100", "m", "0.00010557","(1)"),("ns", "12000000", "m", "0.0002","(2)"),
        ("m", "100", "h", "1.66667","(1)"),("m", "500.99", "h", "8.34983","(2)"),
        ("m", "321", "s", "19,260","(1)"),("m", "0.005", "s", "0.3","(2)"),
        ("m", "500", "ms", "30,000,000","(1)"),("m", "0.48", "ms", "28,800","(2)"),
        ("m", "630", "µs", "37,800,000,000","(1)"),("m", "0.008", "µs", "480,000","(2)"),
        ("m", "0.0044", "ns", "264,000,000","(1)"),("m", "0.0001", "ns", "6,000,000","(2)"),
    ],
    ids=[
        "h_to_s(1)","h_to_s(2)",
        "h_to_ms(1)","h_to_ms(2)",
        "h_to_µs(1)","h_to_µs(2)",
        "h_to_ns(1)","h_to_ns(2)",
        "h_to_m(1)","h_to_m(2)",
        "s_to_h(1)","s_to_h(2)",
        "s_to_ms(1)","s_to_ms(2)",
        "s_to_µs(1)","s_to_µs(2)",
        "s_to_ns(1)","s_to_ns(2)",
        "s_to_m(1)","s_to_m(2)",
        "ms_to_h(1)","ms_to_h(2)",
        "ms_to_s(1)","ms_to_s(2)",
        "ms_to_µs(1)","ms_to_µs(2)",
        "ms_to_ns(1)","ms_to_ns(2)",
        "ms_to_m(1)","ms_to_m(2)",
        "µs_to_h(1)","µs_to_h(2)",
        "µs_to_s(1)","µs_to_s(2)",
        "µs_to_ms(1)","µs_to_ms(2)",
        "µs_to_ns(1)","µs_to_ns(2)",
        "µs_to_m(1)","µs_to_m(2)",
        "ns_to_h(1)","ns_to_h(2)",
        "ns_to_s(1)","ns_to_s(2)",
        "ns_to_ms(1)","ns_to_ms(2)",
        "ns_to_µs(1)","ns_to_µs(2)",
        "ns_to_m(1)","ns_to_m(2)",
        "m_to_h(1)","m_to_h(2)",
        "m_to_s(1)","m_to_s(2)",
        "m_to_ms(1)","m_to_ms(2)",
        "m_to_µs(1)","m_to_µs(2)",
        "m_to_ns(1)","m_to_ns(2)",
    ]
)

def test_convert_time(driver,test_time_from_unit,test_time_from_value,test_time_to_unit,expected_value, transaction_suffix):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_time_from_unit}_to_{test_time_to_unit} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_time_to_unit}")

        output = unit_converter_page.convert_time(
            test_time_from_unit,
            test_time_from_value,
            test_time_to_unit
        )
        print(f"Calculated the time conversion - will confirm it's "f"{expected_value} {test_time_to_unit}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"
