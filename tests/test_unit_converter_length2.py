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
# KILOMETERS
############################################################################################

@pytest.mark.timeout(175)
def test_perform_km_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("kilometer", "1.5", "cm")
            print("Calculated the length - will confirm it's 150,000 cm(s)")
            assert output == "150,000", f"Expected 150,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToCmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("kilometer", "0.05", "cm")
            print("Calculated the length - will confirm it's 5,000 cm(s)")
            assert output == "5,000", f"Expected 5,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToCmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToInches Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("kilometer", "2.9", "inches")
            print("Calculated the length - will confirm it's 114,173 inch(es)")
            assert output == "114,173", f"Expected 114,173 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToInchesConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToInches Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("kilometer", "31", "inches")
            print("Calculated the length - will confirm it's 1,220,470 inch(es)")
            assert output == "1,220,470", f"Expected 1,220,470 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToInchesConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMeters Conversion1"):
        try:
            print("Will calculate the length in meter(s)")
            output = unit_converter_page.convert_length("kilometer", "17.4", "meter")
            print("Calculated the length - will confirm it's 17,400 meter(s)")
            assert output == "17,400", f"Expected 17,400 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMetersConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMeters Conversion2"):
        try:
            print("Will calculate the length in meter(s)")
            output = unit_converter_page.convert_length("kilometer", "0.65", "meter")
            print("Calculated the length - will confirm it's 650 meter(s)")
            assert output == "650", f"Expected 650 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMetersConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_miles_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMiles Conversion1"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("kilometer", "69", "mile")
            print("Calculated the length - will confirm it's 42.8746 mile(s)")
            assert output == "42.8746", f"Expected 42.8746 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMilesConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_miles_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMiles Conversion2"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("kilometer", "300", "mile")
            print("Calculated the length - will confirm it's 186.4113 mile(s)")
            assert output == "186.4113", f"Expected 186.4113 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMilesConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_yd_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToYd Conversion1"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("kilometer", "35", "yd")
            print("Calculated the length - will confirm it's 38,276.46544 yard(s)")
            assert output == "38,276.46544", f"Expected 38,276.46544 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToYdConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_yd_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToYd Conversion2"):
        try:
            print("Will calculate the length in mile(s)")
            output = unit_converter_page.convert_length("kilometer", "0.25", "yd")
            print("Calculated the length - will confirm it's 273.40332 yard(s)")
            assert output == "273.40332", f"Expected 273.40332 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToYdConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("kilometer", "0.001", "ft")
            print("Calculated the length - will confirm it's 3.28084 ft")
            assert output == "3.28084", f"Expected 3.28084 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToFtConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("kilometer", "777", "ft")
            print("Calculated the length - will confirm it's 2,549,212.59843 ft")
            assert output == "2,549,212.59843", f"Expected 2,549,212.59843 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToFtConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("kilometer", "35", "mm")
            print("Calculated the length - will confirm it's 35,000,000 mm")
            assert output == "35,000,000", f"Expected 35,000,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("kilometer", "6974", "mm")
            print("Calculated the length - will confirm it's 6,974,000,000 mm")
            assert output == "6,974,000,000", f"Expected 6,974,000,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToMmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("kilometer", "105", "dm")
            print("Calculated the length - will confirm it's 1,050,000 dm")
            assert output == "1,050,000", f"Expected 1,050,000 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToDmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_km_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform KmToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("kilometer", "0.00018", "dm")
            print("Calculated the length - will confirm it's 1.8 dm")
            assert output == "1.8", f"Expected 1.8 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformKmToDmConversion2")
            raise


############################################################################################
# MILES
############################################################################################

@pytest.mark.timeout(175)
def test_perform_miles_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("mile", "0.65", "cm")
            print("Calculated the length - will confirm it's 104,607.39236 cm(s)")
            assert output == "104,607.39236", f"Expected 104,607.39236 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToCmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("mile", "1.2", "cm")
            print("Calculated the length - will confirm it's 193,121.33975 cm(s)")
            assert output == "193,121.33975", f"Expected 193,121.33975 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToCmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToInches Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("mile", "0.03", "inches")
            print("Calculated the length - will confirm it's 1,900.79679 inch(es)")
            assert output == "1,900.79679", f"Expected 1,900.79679 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToInchesConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToInches Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("mile", "0.0095", "inches")
            print("Calculated the length - will confirm it's 601.91898 inch(es)")
            assert output == "601.91898", f"Expected 601.91898 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToInchesConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToMeters Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("mile", "3.55", "meter")
            print("Calculated the length - will confirm it's 5,713.17297 meter(s)")
            assert output == "5,713.17297", f"Expected 5,713.17297 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToMetersConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToMeters Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("mile", "25", "meter")
            print("Calculated the length - will confirm it's 40,233.61245 meter(s)")
            assert output == "40,233.61245", f"Expected 40,233.61245 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToMetersConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_km_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToKm Conversion1"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("mile", "1", "kilometer")
            print("Calculated the length - will confirm it's 1.60934 meter(s)")
            assert output == "1.60934", f"Expected 1.60934 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToKmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_km_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToKm Conversion2"):
        try:
            print("Will calculate the length in kilometers")
            output = unit_converter_page.convert_length("mile", "55", "kilometer")
            print("Calculated the length - will confirm it's 88.51395 meter(s)")
            assert output == "88.51395", f"Expected 88.51395 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToKmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_yd_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToYd Conversion1"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("mile", "60", "yd")
            print("Calculated the length - will confirm it's 105,600.03267 yard(s)")
            assert output == "105,600.03267", f"Expected 105,600.03267 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToYdConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_yd_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToYd Conversion2"):
        try:
            print("Will calculate the length in yard(s)")
            output = unit_converter_page.convert_length("mile", "0.020", "yd")
            print("Calculated the length - will confirm it's 35.20001 yard(s)")
            assert output == "35.20001", f"Expected 35.20001 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToYdConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("mile", "0.4", "ft")
            print("Calculated the length - will confirm it's 2,112.0006534 ft")
            assert output == "2,112.0006534", f"Expected 2,112.0006534 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToFtConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("mile", "0.00006", "ft")
            print("Calculated the length - will confirm it's 0.3168 ft")
            assert output == "0.3168", f"Expected 0.3168 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToFtConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("mile", "0.00000007", "mm")
            print("Calculated the length - will confirm it's 0.11265 mm")
            assert output == "0.11265", f"Expected 0.11265 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToMmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("mile", "0.008", "mm")
            print("Calculated the length - will confirm it's 12,874.75598 mm")
            assert output == "12,874.75598", f"Expected 12,874.75598 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToMmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("mile", "0.02", "dm")
            print("Calculated the length - will confirm it's 321.8689 dm")
            assert output == "321.8689", f"Expected 321.8689 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToDmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_miles_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform MilesToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("mile", "5", "dm")
            print("Calculated the length - will confirm it's 80,467.22489 dm")
            assert output == "80,467.22489", f"Expected 80,467.22489 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformMilesToDmConversion2")
            raise


############################################################################################
# YARDS
############################################################################################

@pytest.mark.timeout(175)
def test_perform_yards_to_cm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToCm Conversion1"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("yd", "10", "cm")
            print("Calculated the length - will confirm it's 914.4 cm(s)")
            assert output == "914.4", f"Expected 914.4 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToCmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_cm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToCm Conversion2"):
        try:
            print("Will calculate the length in cm")
            output = unit_converter_page.convert_length("yd", "88.3", "cm")
            print("Calculated the length - will confirm it's 8,074.152 cm(s)")
            assert output == "8,074.152", f"Expected 8,074.152 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToCmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_inches_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToInches Conversion1"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("yd", "15.6", "inches")
            print("Calculated the length - will confirm it's 561.59888 inch(es)")
            assert output == "561.59888", f"Expected 561.59888 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToInchesConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_inches_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToInches Conversion2"):
        try:
            print("Will calculate the length in inches")
            output = unit_converter_page.convert_length("yd", "5", "inches")
            print("Calculated the length - will confirm it's 179.99964 inch(es)")
            assert output == "179.99964", f"Expected 179.99964 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToInchesConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_meters_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMeters Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("yd", "346.2", "meter")
            print("Calculated the length - will confirm it's 316.56528 m(s)")
            assert output == "316.56528", f"Expected 316.56528 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMetersConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_meters_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMeters Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("yd", "40", "meter")
            print("Calculated the length - will confirm it's 36.576 m(s)")
            assert output == "36.576", f"Expected 36.576 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMetersConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_kilometers_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToKm Conversion1"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("yd", "835", "kilometer")
            print("Calculated the length - will confirm it's 0.76352 km(s)")
            assert output == "0.76352", f"Expected 0.76352 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToKmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_kilometers_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToKm Conversion2"):
        try:
            print("Will calculate the length in meters")
            output = unit_converter_page.convert_length("yd", "395", "kilometer")
            print("Calculated the length - will confirm it's 0.36119 km(s)")
            assert output == "0.36119", f"Expected 0.36119 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToKmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_miles_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMiles Conversion1"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("yd", "967", "mile")
            print("Calculated the length - will confirm it's 0.54943 mile(s)")
            assert output == "0.54943", f"Expected 0.54943 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMilesConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_miles_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMiles Conversion2"):
        try:
            print("Will calculate the length in miles")
            output = unit_converter_page.convert_length("yd", "25000", "mile")
            print("Calculated the length - will confirm it's 14.20454 mile(s)")
            assert output == "14.20454", f"Expected 14.20454 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMilesConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_ft_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToFt Conversion1"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("yd", "2380", "ft")
            print("Calculated the length - will confirm it's 7,140 ft")
            assert output == "7,140", f"Expected 7,140 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToFtConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_ft_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToFt Conversion2"):
        try:
            print("Will calculate the length in ft")
            output = unit_converter_page.convert_length("yd", "897.543", "ft")
            print("Calculated the length - will confirm it's 2,692.629 ft")
            assert output == "2,692.629", f"Expected 2,692.629 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToFtConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_mm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMm Conversion1"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("yd", "5", "mm")
            print("Calculated the length - will confirm it's 4,572 mm")
            assert output == "4,572", f"Expected 4,572 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_mm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToMm Conversion2"):
        try:
            print("Will calculate the length in mm")
            output = unit_converter_page.convert_length("yd", "38", "mm")
            print("Calculated the length - will confirm it's 34,747.2 mm")
            assert output == "34,747.2", f"Expected 34,747.2 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToMmConversion2")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_dm_conversion1(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToDm Conversion1"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("yd", "585", "dm")
            print("Calculated the length - will confirm it's 5,349.24 dm")
            assert output == "5,349.24", f"Expected 5,349.24 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToDmConversion1")
            raise


@pytest.mark.timeout(175)
def test_perform_yards_to_dm_conversion2(driver):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction("Perform YardsToDm Conversion2"):
        try:
            print("Will calculate the length in dm")
            output = unit_converter_page.convert_length("yd", "999.05", "dm")
            print("Calculated the length - will confirm it's 9,135.3132 dm")
            assert output == "9,135.3132", f"Expected 9,135.3132 but got {output}"
        except Exception:
            capture_error_snapshot(driver, "PerformYardsToDmConversion2")
            raise