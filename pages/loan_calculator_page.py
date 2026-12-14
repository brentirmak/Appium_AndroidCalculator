from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
import time

class LoanCalculatorPage(BasePage):

    HOME_ICON_LOAN_CALC = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Loan Calculator")')
    # Loan
    #HEADER = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_title")')
    HEADER = (AppiumBy.XPATH, '//android.widget.TextView[@text="Loan"]')
    # expect(self.HEADER).to_have_text("Loan")
    # Repayment Method
    REPAYMENT_METHOD_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_pick_payment")')

    NUM0 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_0"]')
    NUM1 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_1"]')
    NUM2 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_2"]')
    NUM3 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_3"]')
    NUM4 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_4"]')
    NUM5 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_5"]')
    NUM6 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_6"]')
    NUM7 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_7"]')
    NUM8 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_8"]')
    NUM9 = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_9"]')
    PERIOD = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_num_dot"]')
    EQUAL_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_equal"]')
    CLEAR_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ac"]')
    OK_BUTTON = (AppiumBy.XPATH, '//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ok"]')
    SAVE_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_save")')

    # Loan Principle
    LOAN_PRINCIPLE_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/et_loan_principal")')
    # Interest
    INTEREST_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/et_loan_interest")')
    # Term
    TERM_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_pick_month")')
    # Total Interest
    TOTAL_INTEREST = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/tv_result_total_interest")')

    def open_from_home(self):
        print("Will click on the Loan Calculator option")
        self.click(self.HOME_ICON_LOAN_CALC)
        assert self.verify_loaded(), "Loan Calculator did not load after clicking"
        print("Loan Calculator option has been clicked")

    def verify_loaded(self):
        print("Will verify Loan Calculator header is displayed")
        page_title = self.find(self.HEADER).text
        print("Page title: ", page_title)
        return self.exists(self.HEADER), page_title

    def select_repayment_method(self):
        print("Will select repayment method - one click for 'Equal Total Payment'")
        self.click(self.REPAYMENT_METHOD_FIELD)
        print("Clicked on 'Select Repayment Method' - 'Equal Total Payment' should be highlighted item")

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

    def enter_loan_principal(self,principal):
        print("Will enter loan principal")
        self.click(self.LOAN_PRINCIPLE_FIELD)
        self.click(self.CLEAR_BUTTON)
        self.enter_number(principal)
        print("Entered the loan principal - will now click on the OK button")
        self.click(self.OK_BUTTON)
        print("Clicked on the OK button")

    def enter_interest(self, interest):
        print("Will enter the interest")
        self.click(self.INTEREST_FIELD)
        self.click(self.CLEAR_BUTTON)
        self.enter_number(interest)
        print("Entered the interest percentage")
        #print("Entered the interest percentage - will now click on the OK button")
        #self.click(self.OK_BUTTON)
        #print("Clicked on the OK button")

    def enter_term(self, term_length):
        term_match = False

        while term_match == False:
            print("Will check the current value for the term")
            term = self.driver.find_element(*self.TERM_FIELD).text
            print("Current term visible on the app: ", term)

            term = int(term)

            if term == term_length:
                print("The term length matches the selected term length in the app")
                term_match = True
            else:
                if term_length > term:
                    print("Will click on the Term (Months) field to change it")
                    self.click(self.TERM_FIELD)
                    print("Clicked on the Years field")
                    time.sleep(2)
                    self.driver.execute_script("mobile: clickGesture", {"x": 154, "y": 1880})
                    print("Increased the month count by 1")
                    self.click(self.SAVE_BUTTON)
                    print("Clicked on the Save button")
                if term_length < term:
                    print("Will click on the Term (Months) field to change it")
                    self.click(self.TERM_FIELD)
                    print("Clicked on the Years field")
                    time.sleep(2)
                    self.driver.execute_script("mobile: clickGesture", {"x": 154, "y": 1568})
                    print("Decreased the month count by 1")
                    self.click(self.SAVE_BUTTON)
                    print("Clicked on the Save button")

    def calculate_equal_principal_payment_repayment_loan(self, loan_principle_amount, interest_percentage, interest_term):
        print("Will calculate the repayment loan")

        principle_payment_repayment_loan = False

        while principle_payment_repayment_loan == False:
            repayment_method = self.driver.find_element(*self.REPAYMENT_METHOD_FIELD).text
            print(f"Repayment Method: {repayment_method}")

            if repayment_method == "Equal Principal Payment":
                print("We have the repayment method we want - proceeding...")
                principle_payment_repayment_loan = True
            else:
                print("We don't have the intended repayment method - need to perform a click")
                self.select_repayment_method()
                print("Performed a click - will check to see if we have the intended repayment method")

        print("Will enter the interest")
        self.enter_interest(interest_percentage)
        print("Entered the interest percentage - will now enter the interest term")
        self.enter_term(interest_term)
        print("Entered the interest term - will now enter the principle")
        self.enter_loan_principal(loan_principle_amount)
        print("Entered the loan principal - will now capture the total interest")
        return self.find(self.TOTAL_INTEREST).text.replace(",", "")

    def calculate_equal_total_payment_repayment_loan(self, loan_principle_amount, interest_percentage):
        print("Will calculate the repayment loan - selecting repayment method of 'Equal Total Payment'")

        total_payment_repayment_loan = False

        repayment_method = self.driver.find_element(*self.REPAYMENT_METHOD_FIELD).text
        print(f"Repayment Method: {repayment_method}")

        while total_payment_repayment_loan == False:
            repayment_method = self.driver.find_element(*self.REPAYMENT_METHOD_FIELD).text
            print(f"Repayment Method: {repayment_method}")

            if repayment_method == "Equal Total Payment":
                print("We have the repayment method we want - proceeding...")
                total_payment_repayment_loan = True
            else:
                print("We don't have the intended repayment method - need to perform a click")
                self.select_repayment_method()
                print("Performed a click - will check to see if we have the intended repayment method")

        print("Will enter the interest")
        self.enter_interest(interest_percentage)
        print("Entered the interest - will now enter the loan principle")
        self.enter_loan_principal(loan_principle_amount)
        #self.click(self.OK_BUTTON)
        #print("Entered the loan principle - will now enter the interest")
        #self.enter_interest(5)
        #print("Entered the interest - will click on the EQUAL button")
        #self.click(self.EQUAL_BUTTON)
        #print("Clicked on the EQUAL button")
        #print("Entered the interest - will enter the term")
        #self.enter_term()
        print("Entered the principle - will capture the total interest")
        return self.find(self.TOTAL_INTEREST).text.replace(",", "")

    def calculate_bullet_payment_repayment_loan(self, loan_principle_amount, interest_percentage):
        print("Will calculate the repayment loan")

        bullet_payment_repayment_loan = False

        while bullet_payment_repayment_loan == False:
            repayment_method = self.driver.find_element(*self.REPAYMENT_METHOD_FIELD).text
            print(f"Repayment Method: {repayment_method}")

            if repayment_method == "Bullet Payment":
                print("We have the repayment method we want - proceeding...")
                bullet_payment_repayment_loan = True
            else:
                print("We don't have the intended repayment method - need to perform a click")
                self.select_repayment_method()
                print("Performed a click - will check to see if we have the intended repayment method")

        print("Will enter the interest")
        self.enter_interest(interest_percentage)
        print("Entered the interest - will now enter the loan principle")
        self.enter_loan_principal(loan_principle_amount)
        #print("Entered the loan principle - will now enter the interest")
        #self.enter_interest(5)
        #print("Entered the interest - will enter the term")
        #self.enter_term()
        print("Entered the principle - will capture the total interest")
        return self.find(self.TOTAL_INTEREST).text.replace(",", "")