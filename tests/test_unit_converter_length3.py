'''
12/5/26 - 49 transactions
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

@pytest.mark.timeout(175)
def test_perform_ft_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToInches Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("ft", "11", "inches")
            print("Calculated the length - will confirm it's 131.99974 inches")
            assert output == "131.99974", f"Expected 131.99974 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToInchesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToInches Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("ft", "68.25", "inches")
            print("Calculated the length - will confirm it's 818.99836 inches")
            assert output == "818.99836", f"Expected 818.99836 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToInchesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMeters Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("ft", "5", "meter")
            print("Calculated the length - will confirm it's 1.524 meters")
            assert output == "1.524", f"Expected 1.524 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMetersConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMeters Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("ft", "666", "meter")
            print("Calculated the length - will confirm it's 202.9968 meters")
            assert output == "202.9968", f"Expected 202.9968 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMetersConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToKm Conversion1"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("ft", "88.22", "kilometer")
            print("Calculated the length - will confirm it's 0.026889 km")
            assert output == "0.026889", f"Expected 0.026889 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToKmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToKm Conversion2"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("ft", "1000", "kilometer")
            print("Calculated the length - will confirm it's 0.3048 km")
            assert output == "0.3048", f"Expected 0.3048 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToKmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_miles_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMiles Conversion1"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("ft", "88.22", "mile")
            print("Calculated the length - will confirm it's 0.016708 miles")
            assert output == "0.016708", f"Expected 0.016708 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMilesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_miles_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMiles Conversion2"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("ft", "125000", "mile")
            print("Calculated the length - will confirm it's 23.67424 miles")
            assert output == "23.67424", f"Expected 23.67424 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMilesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_yd_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToYd Conversion1"):
        try:
            print("Will calculate the length in yards")
            output = unit_converter_page.convert_length("ft", "444", "yd")
            print("Calculated the length - will confirm it's 148 yards")
            assert output == "148", f"Expected 148 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToYdConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_yd_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToYd Conversion2"):
        try:
            print("Will calculate the length in yards")
            output = unit_converter_page.convert_length("ft", "329", "yd")
            print("Calculated the length - will confirm it's 109.66667 yards")
            assert output == "109.66667", f"Expected 109.66667 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToYdConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("ft", "0.006", "mm")
            print("Calculated the length - will confirm it's 1.8288 mm")
            assert output == "1.8288", f"Expected 1.8288 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("ft", "0.089", "mm")
            print("Calculated the length - will confirm it's 27.1272 mm")
            assert output == "27.1272", f"Expected 27.1272 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToMmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("ft", "174", "dm")
            print("Calculated the length - will confirm it's 530.352 dm")
            assert output == "530.352", f"Expected 530.352 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToDmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_ft_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform FtToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("ft", "31115", "dm")
            print("Calculated the length - will confirm it's 94,838.52 dm")
            assert output == "94,838.52", f"Expected 94,838.52 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformFtToDmConversion2")
            raise

############################################################################################
# MM
############################################################################################

@pytest.mark.timeout(175)
def test_perform_mm_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("mm", "55", "cm")
            print("Calculated the length - will confirm it's 5.5 cm(s)")
            assert output == "5.5", f"Expected 5.5 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToCmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("mm", "123456", "cm")
            print("Calculated the length - will confirm it's 12,345.6 cm(s)")
            assert output == "12,345.6", f"Expected 12,345.6 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToCmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToInches Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("mm", "88014", "inches")
            print("Calculated the length - will confirm it's 3,465.11118 inch(es)")
            assert output == "3,465.11118", f"Expected 3,465.11118 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToInchesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToInches Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("mm", "375", "inches")
            print("Calculated the length - will confirm it's 14.76375 inch(es)")
            assert output == "14.76375", f"Expected 14.76375 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToInchesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToMeters Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("mm", "852", "meter")
            print("Calculated the length - will confirm it's 0.852 meters")
            assert output == "0.852", f"Expected 0.852 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToMetersConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToMeters Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("mm", "789000000", "meter")
            print("Calculated the length - will confirm it's 789,000 meters")
            assert output == "789,000", f"Expected 789,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToMetersConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToKm Conversion1"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("mm", "258000", "kilometer")
            print("Calculated the length - will confirm it's 0.258 km")
            assert output == "0.258", f"Expected 0.258 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToKmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToKm Conversion2"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("mm", "666666", "kilometer")
            print("Calculated the length - will confirm it's 0.66667 km")
            assert output == "0.66667", f"Expected 0.66667 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToKmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_miles_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToMiles Conversion1"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("mm", "365", "mile")
            print("Calculated the length - will confirm it's 0.0002268 miles")
            assert output == "0.0002268", f"Expected 0.0002268 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToMilesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_miles_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToMiles Conversion2"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("mm", "772233", "mile")
            print("Calculated the length - will confirm it's 0.47984 miles")
            assert output == "0.47984", f"Expected 0.47984 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToMilesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_yd_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToYd Conversion1"):
        try:
            print("Will calculate the length in yd")
            output = unit_converter_page.convert_length("mm", "99999", "yd")
            print("Calculated the length - will confirm it's 109.36024 yd")
            assert output == "109.36024", f"Expected 109.36024 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToYdConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_yd_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToYd Conversion2"):
        try:
            print("Will calculate the length in yd")
            output = unit_converter_page.convert_length("mm", "555555", "yd")
            print("Calculated the length - will confirm it's 607.56234 yd")
            assert output == "607.56234", f"Expected 607.56234 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToYdConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("mm", "250", "ft")
            print("Calculated the length - will confirm it's 0.82021 ft")
            assert output == "0.82021", f"Expected 0.82021 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToFtConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("mm", "0.1", "ft")
            print("Calculated the length - will confirm it's 0.00032808 ft")
            assert output == "0.00032808", f"Expected 0.00032808 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToFtConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("mm", "600", "dm")
            print("Calculated the length - will confirm it's 6 dm")
            assert output == "6", f"Expected 6 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToDmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_mm_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MmToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("mm", "1285", "dm")
            print("Calculated the length - will confirm it's 12.85 dm")
            assert output == "12.85", f"Expected 12.85 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMmToDmConversion2")
            raise

############################################################################################
# DM
############################################################################################

@pytest.mark.timeout(175)
def test_perform_dm_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("dm", "35", "cm")
            print("Calculated the length - will confirm it's 350 cm(s)")
            assert output == "350", f"Expected 350 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToCmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("dm", "0.25", "cm")
            print("Calculated the length - will confirm it's 2.5 cm(s)")
            assert output == "2.5", f"Expected 2.5 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToCmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToInches Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("dm", "44", "inches")
            print("Calculated the length - will confirm it's 173.228 inch(es)")
            assert output == "173.228", f"Expected 173.228 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToInchesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToInches Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("dm", "8.679", "inches")
            print("Calculated the length - will confirm it's 34.16922 inch(es)")
            assert output == "34.16922", f"Expected 34.16922 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToInchesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMeters Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("dm", "335", "meter")
            print("Calculated the length - will confirm it's 33.5 meters")
            assert output == "33.5", f"Expected 33.5 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMetersConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMeters Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("dm", "10000", "meter")
            print("Calculated the length - will confirm it's 1,000 meters")
            assert output == "1,000", f"Expected 1,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMetersConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToKm Conversion1"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("dm", "655", "kilometer")
            print("Calculated the length - will confirm it's 0.0655 kilometers")
            assert output == "0.0655", f"Expected 0.0655 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToKmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToKm Conversion2"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("dm", "88888", "kilometer")
            print("Calculated the length - will confirm it's 8.8888 kilometers")
            assert output == "8.8888", f"Expected 8.8888 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToKmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_miles_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMiles Conversion1"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("dm", "56565", "mile")
            print("Calculated the length - will confirm it's 3.51479 mile")
            assert output == "3.51479", f"Expected 3.51479 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMilesConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_miles_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMiles Conversion2"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("dm", "2000", "mile")
            print("Calculated the length - will confirm it's 0.12427 mile")
            assert output == "0.12427", f"Expected 0.12427 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMilesConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_yd_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToYd Conversion1"):
        try:
            print("Will calculate the length in yards")
            output = unit_converter_page.convert_length("dm", "0.83", "yd")
            print("Calculated the length - will confirm it's 0.09077 yards")
            assert output == "0.09077", f"Expected 0.09077 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToYdConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_yd_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToYd Conversion2"):
        try:
            print("Will calculate the length in yards")
            output = unit_converter_page.convert_length("dm", "24242", "yd")
            print("Calculated the length - will confirm it's 2,651.13736 yards")
            assert output == "2,651.13736", f"Expected 2,651.13736 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToYdConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("dm", "724", "ft")
            print("Calculated the length - will confirm it's 237.53281 ft")
            assert output == "237.53281", f"Expected 237.53281 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToFtConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("dm", "33", "ft")
            print("Calculated the length - will confirm it's 10.82677 ft")
            assert output == "10.82677", f"Expected 10.82677 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToFtConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("dm", "855", "mm")
            print("Calculated the length - will confirm it's 85,500 mm")
            assert output == "85,500", f"Expected 85,500 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_dm_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform DmToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("dm", "472836", "mm")
            print("Calculated the length - will confirm it's 47,283,600 mm")
            assert output == "47,283,600", f"Expected 47,283,600 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformDmToMmConversion2")
            raise