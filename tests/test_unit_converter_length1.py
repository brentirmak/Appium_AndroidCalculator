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
# CM
############################################################################################

@pytest.mark.timeout(175)
def test_perform_cm_to_in_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToIn Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("cm","400","inches")
            print("Calculated the length - will confirm it's 157.48 inches")
            assert output == "157.48", f"Expected 157.48 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToInConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_in_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToIn Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("cm", "312475", "inches")
            print("Calculated the length - will confirm it's 123,021.4075 inches")
            assert output == "123,021.4075", f"Expected 123,021.4075 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToInConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_cm_to_m_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToM Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("cm", "100", "meter")
            print("Calculated the length - will confirm it's 1 meter(s)")
            assert output == "1", f"Expected 1 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_m_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToM Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("cm", "85000", "meter")
            print("Calculated the length - will confirm it's 850 meter(s)")
            assert output == "850", f"Expected 850 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToKM Conversion1"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("cm", "125750", "kilometer")
            print("Calculated the length - will confirm it's 1.2575 kilometer(s)")
            assert output == "1.2575", f"Expected 1.2575 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToKMConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToKM Conversion2"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("cm", "2695720", "kilometer")
            print("Calculated the length - will confirm it's 26.9572 kilometer(s)")
            assert output == "26.9572", f"Expected 26.9572 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToKMConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_mile_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToMile Conversion1"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("cm", "247508", "mile")
            print("Calculated the length - will confirm it's 1.53794 mile(s)")
            assert output == "1.53794", f"Expected 1.53794 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMileConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_mile_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToMile Conversion2"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("cm", "3850000", "mile")
            print("Calculated the length - will confirm it's 23.92278 mile(s)")
            assert output == "23.92278", f"Expected 23.92278 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMileConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_yard_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToYard Conversion1"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("cm", "395", "yd")
            print("Calculated the length - will confirm it's 4.31977 yard(s)")
            assert output == "4.31977", f"Expected 4.31977 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToYardConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_yard_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToYard Conversion2"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("cm", "575", "yd")
            print("Calculated the length - will confirm it's 6.28828 yard(s)")
            assert output == "6.28828", f"Expected 6.28828 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToYardConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToFt Conversion1"):
        try:
            print("Will calculate the length in feet")
            output = unit_converter_page.convert_length("cm", "2", "ft")
            print("Calculated the length - will confirm it's 0.065617 ft")
            assert output == "0.065617", f"Expected 0.065617 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToFtConversion1")
            raise
        
@pytest.mark.timeout(175)
def test_perform_cm_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToFt Conversion2"):
        try:
            print("Will calculate the length in feet")
            output = unit_converter_page.convert_length("cm", "375.25", "ft")
            print("Calculated the length - will confirm it's 12.31135 ft")
            assert output == "12.31135", f"Expected 12.31135 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToFtConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("cm", "7.9", "mm")
            print("Calculated the length - will confirm it's 79 mm")
            assert output == "79", f"Expected 79 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("cm", "666.25", "mm")
            print("Calculated the length - will confirm it's 6,662.5 mm")
            assert output == "6,662.5", f"Expected 6,662.5 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("cm", "288", "dm")
            print("Calculated the length - will confirm it's 28.8 dm")
            assert output == "28.8", f"Expected 28.8 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_cm_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform CmToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("cm", "888931", "dm")
            print("Calculated the length - will confirm it's 88,893.1 dm")
            assert output == "88,893.1", f"Expected 88,893.1 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformCmToMmConversion2")
            raise

############################################################################################
# INCHES
############################################################################################
@pytest.mark.timeout(175)
def test_perform_in_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("inches", "1", "cm")
            print("Calculated the length - will confirm it's 2.54001 cm(s)")
            assert output == "2.54001", f"Expected 2.54001 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToCmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("inches", "2.905", "cm")
            print("Calculated the length - will confirm it's 7.37871 cm(s)")
            assert output == "7.37871", f"Expected 7.37871 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToCmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_m_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToM Conversion1"):
        try:
            print("Will calculate the length in m")
            output = unit_converter_page.convert_length("inches", "985.12", "meter")
            print("Calculated the length - will confirm it's 25.022098 m(s)")
            assert output == "25.022098", f"Expected 25.022098 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_m_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToM Conversion2"):
        try:
            print("Will calculate the length in m")
            output = unit_converter_page.convert_length("inches", "695.25", "meter")
            print("Calculated the length - will confirm it's 17.65939 m(s)")
            assert output == "17.65939", f"Expected 17.65939 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToKm Conversion1"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("inches", "68942", "kilometer")
            print("Calculated the length - will confirm it's 1.75113 km(s)")
            assert output == "1.75113", f"Expected 1.75113 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToKmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToKm Conversion2"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("inches", "17500000", "kilometer")
            print("Calculated the length - will confirm it's 444.50089 km(s)")
            assert output == "444.50089", f"Expected 444.50089 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToKmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_mile_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToMile Conversion1"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("inches", "214683", "mile")
            print("Calculated the length - will confirm it's 3.38831 km(s)")
            assert output == "3.38831", f"Expected 3.38831 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMileConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_mile_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToMile Conversion2"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("inches", "360", "mile")
            print("Calculated the length - will confirm it's 0.0056818 km(s)")
            assert output == "0.0056818", f"Expected 0.0056818 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMileConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_yard_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToYard Conversion1"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("inches", "654", "yd")
            print("Calculated the length - will confirm it's 18.1667 yd(s)")
            assert output == "18.1667", f"Expected 18.1667 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToYardConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_yard_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToYard Conversion2"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("inches", "1000", "yd")
            print("Calculated the length - will confirm it's 27.77783 yd(s)")
            assert output == "27.77783", f"Expected 27.77783 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToYardConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("inches", "555", "ft")
            print("Calculated the length - will confirm it's 46.25009 ft")
            assert output == "46.25009", f"Expected 46.25009 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToFtConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("inches", "0.77", "ft")
            print("Calculated the length - will confirm it's 0.064167 ft")
            assert output == "0.064167", f"Expected 0.064167 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToFtConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_in_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("inches", "0.4", "mm")
            print("Calculated the length - will confirm it's 10.16002 mm")
            assert output == "10.16002", f"Expected 10.16002 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("inches", "2028", "mm")
            print("Calculated the length - will confirm it's 51,511.30302 mm")
            assert output == "51,511.30302", f"Expected 51,511.30302 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToMmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("inches", "288", "dm")
            print("Calculated the length - will confirm it's 73.15215 dm")
            assert output == "73.15215", f"Expected 73.15215 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToDmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_in_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform InchToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("inches", "35", "dm")
            print("Calculated the length - will confirm it's 8.89002 dm")
            assert output == "8.89002", f"Expected 8.89002 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformInchToDmConversion2")
            raise

############################################################################################
# METERS
############################################################################################

@pytest.mark.timeout(175)
def test_perform_meter_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("meter", "2", "cm")
            print("Calculated the length - will confirm it's 200 cm(s)")
            assert output == "200", f"Expected 200 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToCmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("meter", "333.99", "cm")
            print("Calculated the length - will confirm it's 33,399 cm(s)")
            assert output == "33,399", f"Expected 33,399 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToCmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_inch_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToInch Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("meter", "20", "inches")
            print("Calculated the length - will confirm it's 787.4 in")
            assert output == "787.4", f"Expected 787.4 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToInchConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_inch_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToInch Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("meter", "0.85", "inches")
            print("Calculated the length - will confirm it's 33.4645 in")
            assert output == "33.4645", f"Expected 33.4645 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToInchConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToKm Conversion1"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("meter", "8900", "kilometer")
            print("Calculated the length - will confirm it's 8.9 km")
            assert output == "8.9", f"Expected 8.9 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToKmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToKm Conversion2"):
        try:
            print("Will calculate the length in km")
            output = unit_converter_page.convert_length("meter", "740550", "kilometer")
            print("Calculated the length - will confirm it's 740.55 km")
            assert output == "740.55", f"Expected 740.55 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToKmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_mile_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToMile Conversion1"):
        try:
            print("Will calculate the length in mile")
            output = unit_converter_page.convert_length("meter", "317064", "mile")
            print("Calculated the length - will confirm it's 197.014375 mile(s)")
            assert output == "197.014375", f"Expected 197.014375 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToMileConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_mile_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToMile Conversion2"):
        try:
            print("Will calculate the length in mile")
            output = unit_converter_page.convert_length("meter", "194250", "mile")
            print("Calculated the length - will confirm it's 120.70132 mile(s)")
            assert output == "120.70132", f"Expected 120.70132 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToMileConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_yard_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToYard Conversion1"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("meter", "95", "yd")
            print("Calculated the length - will confirm it's 103.89326 mile(s)")
            assert output == "103.89326", f"Expected 103.89326 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToYardConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_yard_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToYard Conversion2"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("meter", "250", "yd")
            print("Calculated the length - will confirm it's 273.40332 mile(s)")
            assert output == "273.40332", f"Expected 273.40332 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToYardConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("meter", "391", "ft")
            print("Calculated the length - will confirm it's 1,282.8084 ft")
            assert output == "1,282.8084", f"Expected 1,282.8084 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToFtConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("meter", "1500", "ft")
            print("Calculated the length - will confirm it's 4,921.25984 ft")
            assert output == "4,921.25984", f"Expected 4,921.25984 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToFtConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("meter", "2.03", "mm")
            print("Calculated the length - will confirm it's 2,030 mm")
            assert output == "2,030", f"Expected 2,030 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToMmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("meter", "888", "mm")
            print("Calculated the length - will confirm it's 888,000 mm")
            assert output == "888,000", f"Expected 888,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToMmConversion2")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("meter", "2.005", "dm")
            print("Calculated the length - will confirm it's 20.05 dm")
            assert output == "20.05", f"Expected 20.05 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToDmConversion1")
            raise

@pytest.mark.timeout(175)
def test_perform_meter_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MeterToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("meter", "55.88", "dm")
            print("Calculated the length - will confirm it's 558.8 dm")
            assert output == "558.8", f"Expected 558.8 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMeterToDmConversion2")
            raise
