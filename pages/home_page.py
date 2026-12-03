from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

import time
import os

class HomePage(BasePage):

    LANGUAGE_HEADER = (AppiumBy.XPATH,'//android.widget.TextView[@text="Language"]')
    TEST_AD_HEADER = (AppiumBy.XPATH,'//android.widget.TextView[@text="Test Ad"]')
    LANGUAGE_CONFIRM_ICON = (AppiumBy.XPATH,'//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_submit"]')
    NEXT_BUTTON = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_next"]')
    HOME_HEADER = (AppiumBy.XPATH, '//android.widget.TextView[@text="Home"]')
    CLOSE_POPUP_ICON = (AppiumBy.XPATH, '//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btnClose"]')
    CLOSE_AD_ICON = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("Ad closed")')


    def load_landing_page(self):
        run_type = self.get_run_type()

        if run_type.lower() == "jenkins":
            print("We are running from Jenkins - adding 15 seconds sleep time")
            time.sleep(15)
        else:
            print("This is a manual run - adding 5 seconds sleep time")
            time.sleep(5)

        home_loaded = False
        counter = 0

        while home_loaded == False & counter < 30:
            print("\nCounter: ", counter)
            print("Checking for Test Ad")
            self.verify_test_ad()
            print("Test Ad found - Clicking close ad")
            self.dismiss_test_ad()
            print("Attempted to close ad - Verifying Home header")
            home_check = self.verify_home_header()

            if home_check:
                home_loaded = True
                print("Home header found")
            else:
                home_loaded = False
                print("Home header not found yet")
                counter = counter + 1

                print("Will check to see if the Close icon is displayed")

                try:
                    close_icon = WebDriverWait(self.driver, 5).until(
                        EC.visibility_of_element_located(self.CLOSE_AD_ICON)
                    )

                    if close_icon.is_displayed():
                        print("Close icon is displayed - we should click on it to close it")
                        close_icon.click()
                        print("Clicked on the close icon and closed it - setting home_loaded to True")
                        home_loaded = True
                except:
                    print("Close icon not found yet")

            if counter == 2 or counter == 5 or counter == 8:
                print("1st variation - Ad may have a different look and feel - will attempt to close it")
                self.dismiss_test_ad_alt()
                print("1st variation - Attempted to close the ad with the different look and feel")

            if counter == 3 or counter == 6 or counter == 9:
                print("2nd variation - Ad may have a different look and feel - will attempt to close it")
                self.dismiss_test_ad_alt2()
                print("2nd variation - Attempted to close the ad with the different look and feel")

            if counter == 4 or counter == 7 or counter == 10:
                print("3rd variation - Ad may have a different look and feel - will attempt to close it")
                self.dismiss_test_ad_alt3()
                print("3rd variation - Attempted to close the ad with the different look and feel")

            if counter == 11:
                print("Need to break out of loop and fail test")
                return False

        return True

    def verify_home_header(self):
        print("Verifying Home header")
        try:
            test = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.HOME_HEADER)
            )
            return True
        except:
            return False

    def verify_test_ad(self):
        print("Checking for Test Ad header")
        try:
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.TEST_AD_HEADER)
            )
            print("Test Ad header found")
            return True
        except:
            print("Test Ad header NOT found")
            return False

    def dismiss_test_ad(self):
        self.driver.execute_script("mobile: clickGesture", {"x": 1015, "y": 215})

    def dismiss_test_ad_alt(self):
        self.driver.execute_script("mobile: clickGesture", {"x": 999, "y": 99})

    def dismiss_test_ad_alt2(self):
        self.driver.execute_script("mobile: clickGesture", {"x": 135, "y": 2280})

    def dismiss_test_ad_alt3(self):
        self.driver.execute_script("mobile: clickGesture", {"x": 989, "y": 164})

    def get_run_type(self):
        if "JENKINS_SERVER_COOKIE" in os.environ or "BUILD_NUMBER" in os.environ:
            return "jenkins"
        return "manual"