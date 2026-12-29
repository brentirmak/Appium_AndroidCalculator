import pytest
from pages.side_menu_page import SideMenuPage
from pages.home_page import HomePage
from pages.gpa_calculator_page import GPACalculatorPage
from utils.helpers import appium_transaction

@pytest.mark.timeout(300)
def test_access_gpa_calculator(driver):
    side_menu = SideMenuPage(driver)
    gpa_calculator_page = GPACalculatorPage(driver)
    home = HomePage(driver)

    with appium_transaction(f"1-Access GPA Calculator"):
        print("Checking to see if we're at Home screen")
        if not home.load_landing_page():
            print("Not at Home screen")

        try:
            print("1st try - Will click on the side menu item for GPA Calculator")
            side_menu.click_gpa_calculator()
            print("1st try - Clicked on the side menu item for GPA Calculator - will verify that the GPA Calculator page is loaded")
            is_displayed, page_title = gpa_calculator_page.verify_loaded()

            assert is_displayed, "GPA Calculator header is not displayed"
            assert page_title == "GPA Calculator", f"Expected page title 'GPA Calculator' but found '{page_title}'"
        except:
            print("2nd try - Will click on the side menu item for GPA Calculator")
            side_menu.click_gpa_calculator()
            print("2nd try - Clicked on the side menu item for GPA Calculator - will verify that the GPA Calculator page is loaded")
            is_displayed, page_title = gpa_calculator_page.verify_loaded()

            assert is_displayed, "GPA Calculator header is not displayed"
            assert page_title == "GPA Calculator", f"Expected page title 'GPA Calculator' but found '{page_title}'"

@pytest.mark.timeout(175)
def test_list_cleanup(driver):
    gpa_calculator_page = GPACalculatorPage(driver)

    with appium_transaction(f"2-List Cleanup"):
        subject_exists = True
        while subject_exists:
            print("Will verify that there's a subject entry in the list")
            record_exists = gpa_calculator_page.verify_top_course_entry()
            print("Record exists: ", record_exists)
            if record_exists:
                print("A record exits - will proceed with deleting the subject")
                gpa_calculator_page.delete_top_subject()
            else:
                gpa_calculator_page.verify_no_data()
                subject_exists = False
                print("There are no records to be deleted")

COURSE_DATA = [
    ([("MATH", 3, 92), ("PE", 2, 95), ("ENGLISH", 4, 88), ("HISTORY", 3, 80), ("FRENCH", 2, 94),
      ("SCIENCE", 3, 83), ("GEOGRAPHY", 3, 97)], 20.00, 89.30, 1,),
    ([("BIOLOGY", 3, 89), ("CHEMISTRY", 3, 85), ("GERMAN", 3, 98), ("GYM", 2, 92), ("LITERATURE", 3, 82),
      ("MUSIC", 2, 98), ("SOCIAL STUDIES", 4, 92)], 20.00, 90.50, 2,),
    ([("ART", 2, 96), ("ENGLISH", 3, 78), ("GEOGRAPHY", 3, 76), ("HISTORY", 3, 88), ("ITALIAN", 3, 75),
      ("MATH", 4, 89), ("SCIENCE", 3, 78)], 21.00, 82.52, 3,),
    ([("ART", 2, 100), ("BIOLOGY", 3, 95), ("ENGLISH", 4, 95), ("FRENCH", 3, 95), ("GEOGRAPHY", 3, 98),
      ("GERMAN", 3, 98), ("GYM", 4, 100), ("HISTORY", 3, 97), ("MATH", 4, 95), ("MUSIC", 3, 98),
      ("SCIENCE", 3, 95)], 35.00, 96.80, 4,),
]

@pytest.fixture(scope="class", params=COURSE_DATA, ids=[1, 2, 3, 4])
def course_data(request):
    return request.param

class TestSubjectList:
    @pytest.mark.timeout(175)
    def test_add_subject_to_list(self, driver, course_data):
        courses, expected_total_credits, expected_total_gpa, transaction_suffix = course_data
        gpa_calculator_page = GPACalculatorPage(driver)

        with appium_transaction(f"3-Add Subjects To List {transaction_suffix}"):
            for subject, credit, grade in courses:
                if subject != "n/a":
                    print("Will click on the Click Add a Subject button")
                    gpa_calculator_page.click_add_a_subject_button()
                    print("Accessed Add a Subject screen")

                    print("Will add a subject to list")
                    gpa_calculator_page.enter_subject_details(subject, credit, grade)
                    print("Subject has been added to list")

            total_credits, total_gpa = gpa_calculator_page.capture_total_credit()

            assert float(total_credits) == float(expected_total_credits), f"Expected {expected_total_credits} but got {total_credits}"
            assert float(total_gpa) == float(expected_total_gpa), f"Expected {expected_total_gpa} but got {total_gpa}"

    @pytest.mark.timeout(175)
    def test_delete_subject_from_list(self, driver, course_data):
        courses, expected_total_credits, expected_total_gpa, transaction_suffix = course_data
        gpa_calculator_page = GPACalculatorPage(driver)

        with appium_transaction(f"4-Delete Subjects From List {transaction_suffix}"):
            subject_exists = True
            while subject_exists:
                print("Will verify that there's a subject entry in the list")
                record_exists = gpa_calculator_page.verify_top_course_entry()
                print("Record exists: ", record_exists)
                if record_exists:
                    print("A record exits - will proceed with deleting the subject")
                    gpa_calculator_page.delete_top_subject()
                else:
                    gpa_calculator_page.verify_no_data()
                    subject_exists = False
                    print("There are no records to be deleted")

