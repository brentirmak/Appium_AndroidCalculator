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
    REPAYMENT_METHOD_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_pick_payment")')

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
    EQUAL_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_equal"]')
    CLEAR_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ac"]')
    OK_BUTTON = (AppiumBy.XPATH, '//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ok"]')
    SAVE_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/btn_save")')

    # Loan Principle
    LOAN_PRINCIPLE_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/et_loan_principal")')
    # Interest
    INTEREST_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("calculator.currencyconverter.tipcalculator.unitconverter:id/et_loan_interest")')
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

    def enter_loan_principal(self,principal):
        print("Will enter loan principal")

        self.click(self.LOAN_PRINCIPLE_FIELD)
        self.click(self.CLEAR_BUTTON)

        for i in str(principal):
            if i == "0":
                print("Will click on '0'")
                self.click(self.NUM0)
                print("Clicked on '0'")
            elif i == "1":
                print("Will click on '1'")
                self.click(self.NUM1)
                print("Clicked on '1'")
            if i == "2":
                print("Will click on '2'")
                self.click(self.NUM2)
                print("Clicked on '2'")
            elif i == "3":
                print("Will click on '3'")
                self.click(self.NUM3)
                print("Clicked on '3'")
            if i == "4":
                print("Will click on '4'")
                self.click(self.NUM4)
                print("Clicked on '4'")
            elif i == "5":
                print("Will click on '5'")
                self.click(self.NUM5)
                print("Clicked on '5'")
            if i == "6":
                print("Will click on '6'")
                self.click(self.NUM6)
                print("Clicked on '6'")
            elif i == "7":
                print("Will click on '7'")
                self.click(self.NUM7)
                print("Clicked on '7'")
            elif i == "8":
                print("Will click on '8'")
                self.click(self.NUM8)
                print("Clicked on '8'")
            elif i == "9":
                print("Will click on '9'")
                self.click(self.NUM9)
                print("Clicked on '9'")
        print("Entered the loan principal - will now click on the OK button")
        self.click(self.OK_BUTTON)
        print("Clicked on the OK button")

    def enter_interest(self, interest):
        print("Will enter the interest")
        self.click(self.INTEREST_FIELD)
        self.click(self.CLEAR_BUTTON)

        for i in str(interest):
            if i == "0":
                print("Will click on '0'")
                self.click(self.NUM0)
                print("Clicked on '0'")
            elif i == "1":
                print("Will click on '1'")
                self.click(self.NUM1)
                print("Clicked on '1'")
            elif i == "2":
                print("Will click on '2'")
                self.click(self.NUM2)
                print("Clicked on '2'")
            elif i == "3":
                print("Will click on '3'")
                self.click(self.NUM3)
                print("Clicked on '3'")
            elif i == "4":
                print("Will click on '4'")
                self.click(self.NUM4)
                print("Clicked on '4'")
            elif i == "5":
                print("Will click on '5'")
                self.click(self.NUM5)
                print("Clicked on '5'")
            elif i == "6":
                print("Will click on '6'")
                self.click(self.NUM6)
                print("Clicked on '6'")
            elif i == "7":
                print("Will click on '7'")
                self.click(self.NUM7)
                print("Clicked on '7'")
            elif i == "8":
                print("Will click on '8'")
                self.click(self.NUM8)
                print("Clicked on '8'")
            elif i == "9":
                print("Will click on '9'")
                self.click(self.NUM9)
                print("Clicked on '9'")

    def enter_term(self):
        print("Will check the current value for the term")
        term = self.driver.find_element(*self.TERM_FIELD).text
        print("Current term: ", term)
        if term == "240":
            print("Term is 240 months, hence we will set it to 228 months (19 years)")
            print("Will enter the term")
            self.click(self.TERM_FIELD)
            print("Will select 19 months")
            time.sleep(1)
            self.driver.execute_script("mobile: clickGesture", {"x": 151, "y": 1573})
            print("Clicked on 'Select Term' - '19 months' - will click on the Save button")
            self.click(self.SAVE_BUTTON)
        elif term == "228":
            print("Term is already at 228 months (19 years) - nothing to do")

    def calculate_equal_principal_payment_repayment_loan(self, loan_principle_amount):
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

        print("Will enter the loan principle")
        self.enter_loan_principal(loan_principle_amount)
        #self.click(self.OK_BUTTON)
        #print("Entered the loan principle - will now enter the interest")
        #self.enter_interest(5)
        #self.click(self.OK_BUTTON)
        #print("Entered the interest - will click on the EQUAL button")
        #self.click(self.EQUAL_BUTTON)
        #print("Clicked on the EQUAL button")
        #print("Entered the interest - will enter the term")
        #self.enter_term()
        print("Will capture the total interest")
        return self.find(self.TOTAL_INTEREST).text.replace(",", "")

    def calculate_equal_total_payment_repayment_loan(self, loan_principle_amount):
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

        print("'Equal Total Payment' selected - Will enter the loan principle")
        self.enter_loan_principal(loan_principle_amount)
        #self.click(self.OK_BUTTON)
        #print("Entered the loan principle - will now enter the interest")
        #self.enter_interest(5)
        #print("Entered the interest - will click on the EQUAL button")
        #self.click(self.EQUAL_BUTTON)
        #print("Clicked on the EQUAL button")
        #print("Entered the interest - will enter the term")
        #self.enter_term()

        return self.find(self.TOTAL_INTEREST).text.replace(",", "")

    def calculate_bullet_payment_repayment_loan(self):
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

        print("Will enter the loan principle")
        self.enter_loan_principal(100)
        #print("Entered the loan principle - will now enter the interest")
        #self.enter_interest(5)
        #print("Entered the interest - will enter the term")
        #self.enter_term()

        return self.find(self.TOTAL_INTEREST).text.replace(",", "")