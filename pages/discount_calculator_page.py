from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class DiscountCalculatorPage(BasePage):
    DISCOUNT_CALCULATOR_MENU_OPTION = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Discount Calculator")')
    DISCOUNT_CALCULATOR_HEADER = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Discount")')
    TAX_RATE_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_tax_rate"]')
    ORIGINAL_PRICE_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_origin_price"]')
    DISCOUNT_PERCENTAGE_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_discount"]')

    NUM9 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_9"]')
    NUM8 = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_8"]')
    NUM7 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_7"]')
    NUM6 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_6"]')
    NUM5 = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_5"]')
    NUM4 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_4"]')
    NUM3 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_3"]')
    NUM2 = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_2"]')
    NUM1 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_1"]')
    NUM0 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_0"]')
    PERIOD = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_dot"]')

    CLEAR_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ac"]')
    EQUAL_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_equal")')
    RESULT_HEADER = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_result_title")')
    AMOUNT_SAVED_HEADER = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_amount")')
    FINAL_PRICE_HEADER = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_total_price")')
    FINAL_AMOUNT_SAVED_VALUE = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_amount_value")')
    FINAL_TAX_VALUE = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_tax_value")')
    FINAL_PRICE_VALUE = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_total_price_value")')
    MINI_MENU = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_more")')
    CLEAR_ALL_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/recycleActions")')
    CONFIRM_CLEAR_ALL_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_save")')

    def enter_number(self, number):
        digits = {
            "0": self.NUM0, "1": self.NUM1, "2": self.NUM2,
            "3": self.NUM3, "4": self.NUM4, "5": self.NUM5,
            "6": self.NUM6, "7": self.NUM7, "8": self.NUM8,
            "9": self.NUM9, ".": self.PERIOD,
        }
        for digit in str(number):
            print(f"Will click on '{digit}'")
            self.click(digits[digit])
            print(f"Clicked on '{digit}'")

    def enter_tax_percentage(self,tax_percentage):
        print("Will enter the tax percentage")
        self.click(self.TAX_RATE_FIELD)
        self.click(self.CLEAR_BUTTON)
        self.enter_number(tax_percentage)
        print("Entered the tax percentage")

    def enter_original_price(self,original_price):
        print("Will enter the original price")
        self.click(self.ORIGINAL_PRICE_FIELD)
        self.click(self.CLEAR_BUTTON)
        self.enter_number(original_price)
        print("Entered the original price")

    def enter_discount_percentage(self,discount_percentage):
        print("Will enter the discount percentage")
        self.click(self.DISCOUNT_PERCENTAGE_FIELD)
        self.click(self.CLEAR_BUTTON)
        self.enter_number(discount_percentage)
        print("Entered the discount percentage")

    def open_from_home(self):
        print("Will click on the Discount Calculator option")
        self.click(self.DISCOUNT_CALCULATOR_MENU_OPTION)
        assert self.verify_loaded(), "Discount Calculator did not load after clicking"
        print("Discount Calculator option has been clicked")

    def verify_loaded(self):
        print("Will verify BMI Calculator header is displayed")
        page_title = self.find(self.DISCOUNT_CALCULATOR_HEADER).text
        print("Page title: ", page_title)
        return self.exists(self.DISCOUNT_CALCULATOR_HEADER), page_title

    def calculate_discount(self, tax, original_price, discount):
        print("Will enter the tax percentage")
        self.enter_tax_percentage(tax)
        print("Entered the tax percentage")
        print("Will enter the original price")
        self.enter_original_price(original_price)
        print("Entered the original price")
        print("Will enter the discount percentage")
        self.enter_discount_percentage(discount)
        print("Entered the discount percentage")
        self.click(self.EQUAL_BUTTON)
        print("Capturing the results...")
        return self.find(self.FINAL_AMOUNT_SAVED_VALUE).text, self.find(self.FINAL_TAX_VALUE).text, self.find(self.FINAL_PRICE_VALUE).text

    def clear_entries(self, timeout=5):
        print("Will clear all the entries - checking for the Mini Menu")
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(self.MINI_MENU)
            )
        except TimeoutException:
            raise TimeoutException("Mini Menu not found - no previous entries to clear")

        print("Clicked on the Mini Menu - will click on the Clear All option")
        self.click(self.MINI_MENU)
        self.click(self.CLEAR_ALL_BUTTON)
        print("Clicked on the Clear All button - will click on the Delete button")
        self.click(self.CONFIRM_CLEAR_ALL_BUTTON)
        print("Clicked on Delete button to Clear All entries")




