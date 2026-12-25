'''
11/13/26 - 61 transactions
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
            print("1st try - Clicked on the conversion type option - will select the Mass option")
            unit_converter_page.select_conversion_type_value("Mass")
            print("1st try - Selected the Mass option - will verify that the Mass option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Mass", f"Expected 'Mass' but got '{conversion_type}'"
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
            print("2nd try - Clicked on the conversion type option - will select the Mass option")
            unit_converter_page.select_conversion_type_value("Mass")
            print("2nd try - Selected the Length option - will verify that the Mass option is displayed")

            conversion_type = unit_converter_page.get_conversion_type()
            assert conversion_type == "Mass", f"Expected 'Mass' but got '{conversion_type}'"


@pytest.mark.parametrize(
    "test_length_from_unit, test_length_from_value, test_length_to_unit, expected_value, transaction_suffix",
    [
        ("kg", "2", "lb", "4.40925","(1)"),("kg", "950", "lb", "2,094.39149","(2)"),
        ("kg", "1", "mg", "1,000,000","(1)"),("kg", "0.35", "mg", "350,000","(2)"),
        ("kg", "28", "g", "28,000","(1)"),("kg", "0.9", "g", "900","(2)"),
        ("kg", "4", "oz", "141.096","(1)"),("kg", "88", "oz", "3,104.112","(2)"),
        ("kg", "364855", "t", "364.855","(1)"),("kg", "2500", "t", "2.5","(2)"),
        ("lb", "970", "kg", "439.9846","(1)"),("lb", "18", "kg", "8.16466","(2)"),
        ("lb", "0.085", "mg", "38,555.35145","(1)"),("lb", "3.70", "mg", "1,678,291.76888","(2)"),
        ("lb", "5", "g", "2,267.96185","(1)"),("lb", "2.05", "g", "929.86436","(2)"),
        ("lb", "0.008", "oz", "0.128","(1)"),("lb", "0.00075", "oz", "0.012","(2)"),
        ("lb", "689", "t", "0.31253","(1)"),("lb", "3620", "t", "1.642","(2)"),
        ("mg", "1000000", "kg", "1","(1)"),("mg", "9725000", "kg", "9.725","(2)"),
        ("mg", "916247", "lb", "2.019979","(1)"),("mg", "250000", "lb", "0.55116","(2)"),
        ("mg", "10000", "g", "10","(1)"),("mg", "123", "g", "0.123","(2)"),
        ("mg", "672143", "oz", "23.70917","(1)"),("mg", "5555", "oz", "0.19595","(2)"),
        ("mg", "975000000", "t", "0.975","(1)"),("mg", "350000", "t", "0.00035","(2)"),
        ("g", "1000", "kg", "1","(1)"),("g", "650250", "kg", "650.25","(2)"),
        ("g", "940", "lb", "2.072345","(1)"),("g", "38100.55", "lb", "83.99733","(2)"),
        ("g", "970295", "mg", "970,295,000","(1)"),("g", "0.33", "mg", "330","(2)"),
        ("g", "742", "oz", "26.17331","(1)"),("g", "0.25", "oz", "0.0088185","(2)"),
        ("g", "35000000", "t", "35","(1)"),("g", "275000", "t", "0.275","(2)"),
        ("oz", "3625", "kg", "102.76691","(1)"),("oz", "490", "kg", "13.89125","(2)"),
        ("oz", "905", "lb", "56.56244","(1)"),("oz", "3891.33", "lb", "243.20786","(2)"),
        ("oz", "0.55", "mg", "15,592.2209","(1)"),("oz", "0.0095", "mg", "269.32018","(2)"),
        ("oz", "1000", "g", "28,349.49254","(1)"),("oz", "0.8", "g", "22.67959","(2)"),
        ("oz", "1000000", "t", "28.34949","(1)"),("oz", "25000", "t", "0.70874","(2)"),
        ("t", "1.5", "kg", "1,500","(1)"),("t", "0.65", "kg", "650","(2)"),
        ("t", "0.03", "lb", "66.13868","(1)"),("t", "22.8", "lb", "50,265.39578","(2)"),
        ("t", "0.009", "mg", "9,000,000","(1)"),("t", "0.00065", "mg", "650,000","(2)"),
        ("t", "0.289", "g", "289,000","(1)"),("t", "6.4", "g", "6,400,000","(2)"),
        ("t", "50", "oz", "1,763,700","(1)"),("t", "0.115", "oz", "4,056.51","(2)"),
    ],
    ids=[
        "kg_to_lb(1)","kg_to_lb(2)",
        "kg_to_mg(1)","kg_to_mg(2)",
        "kg_to_g(1)","kg_to_g(2)",
        "kg_to_oz(1)","kg_to_oz(2)",
        "kg_to_t(1)","kg_to_t(2)",
        "lb_to_kg(1)","lb_to_kg(2)",
        "lb_to_mg(1)","lb_to_mg(2)",
        "lb_to_g(1)","lb_to_g(2)",
        "lb_to_oz(1)","lb_to_oz(2)",
        "lb_to_t(1)","lb_to_t(2)",
        "mg_to_kg(1)","mg_to_kg(2)",
        "mg_to_lb(1)","mg_to_lb(2)",
        "mg_to_g(1)","mg_to_g(2)",
        "mg_to_oz(1)","mg_to_oz(2)",
        "mg_to_t(1)","mg_to_t(2)",
        "g_to_kg(1)","g_to_kg(2)",
        "g_to_lb(1)","g_to_lb(2)",
        "g_to_mg(1)","g_to_mg(2)",
        "g_to_oz(1)","g_to_oz(2)",
        "g_to_t(1)","g_to_t(2)",
        "oz_to_kg(1)","oz_to_kg(2)",
        "oz_to_lb(1)","oz_to_lb(2)",
        "oz_to_mg(1)","oz_to_mg(2)",
        "oz_to_g(1)","oz_to_g(2)",
        "oz_to_t(1)","oz_to_t(2)",
        "t_to_kg(1)","t_to_kg(2)",
        "t_to_lb(1)","t_to_lb(2)",
        "t_to_mg(1)","t_to_mg(2)",
        "t_to_g(1)","t_to_g(2)",
        "t_to_oz(1)","t_to_oz(2)",
    ]
)

def test_convert_mass(driver,test_length_from_unit,test_length_from_value,test_length_to_unit,expected_value, transaction_suffix):
    unit_converter_page = UnitConverterPage(driver)

    with appium_transaction(f"Perform {test_length_from_unit}_to_{test_length_to_unit} Conversion {transaction_suffix}"):
        print(f"Will calculate the area in {test_length_to_unit}")

        output = unit_converter_page.convert_mass(
            test_length_from_unit,
            test_length_from_value,
            test_length_to_unit
        )
        print(f"Calculated the length conversion - will confirm it's "f"{expected_value} {test_length_to_unit}")

        assert output == expected_value, f"Expected {expected_value} but got {output}"

