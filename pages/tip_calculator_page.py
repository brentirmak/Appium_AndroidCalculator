from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    NoSuchElementException,
    TimeoutException,
)
from pages.base_page import BasePage

class TipCalculatorPage(BasePage):

    HEADER = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/tv_title"]')
    TIP_ON_FIELD = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id = "calculator.currencyconverter.tipcalculator.unitconverter:id/tv_switch_title"]')
    BILL_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_bill"]')
    PEOPLE_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_people_count"]')
    TIP_PERCENTAGE_FORMAT = (AppiumBy.XPATH, '//android.widget.RadioButton[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/radio_tio_p"]')
    TIP_VALUE_FORMAT = (AppiumBy.XPATH,'//android.widget.RadioButton[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/radio_tio_v"]')
    TIP_FIELD = (AppiumBy.XPATH,'//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_tip"]')
    TAX_PERCENTAGE_FORMAT = (AppiumBy.XPATH,'//android.widget.RadioButton[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/radio_tax_p"]')
    TAX_VALUE_FORMAT = (AppiumBy.XPATH,'//android.widget.RadioButton[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/radio_tax_v"]')
    TAX_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/et_tax_rate"]')
    TOTAL = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/tv_final_amount_value"]')
    TOTAL_PER_PERSON = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/tv_average_amount_value"]')
    TIP = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/tv_final_amount_tip"]')
    TIP_PER_PERSON = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/tv_tips_pp_value"]')
    CHECK_MARK_BUTTON = (AppiumBy.XPATH,'//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ok"]')
    CLEAR_MORE = (AppiumBy.XPATH,'//android.widget.ImageView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_more"]')
    CLEAR_RECYCLE = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/recycleActions"]')
    CLEAR_SAVE = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_save"]')
    CLEAR_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_ac"]')
    EQUAL_BTN = (AppiumBy.XPATH,'//android.widget.TextView[@resource-id="calculator.currencyconverter.tipcalculator.unitconverter:id/btn_equal"]')

    def clear_previous_entries(self):
        print("Will click on the Clear-More button")
        if self.safe_click(self.CLEAR_MORE):
            print("Will click on the Clear-Recycle button")
            self.safe_click(self.CLEAR_RECYCLE)
            print("Will click on the Clear-Save button")
            self.safe_click(self.CLEAR_SAVE)

    def verify_loaded(self):
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(self.HEADER,"Tip")
        )
        return True, "Tip"

    def calculate_tip(self, tip_type, bill, num_of_people, tip_format, tip, tax_format, tax):
        tip_on_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.TIP_ON_FIELD))
        tip_on_value_from_app = tip_on_field.text

        print(f"Captured tip on value from app: {tip_on_value_from_app}")
        print(f"Tip type from parameter: {tip_type}")

        if tip_on_value_from_app == tip_type:
            print("The values from the application and the parameters match - no need to change")
        else:
            print("The values from the application and the parameters do NOT match - need to click for them to match")
            self.click(self.TIP_ON_FIELD)
            tip_on_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.TIP_ON_FIELD))
            tip_on_value_from_app = tip_on_field.text
            print(f"Recaptured tip on value from app: {tip_on_value_from_app}")
            print(f"Tip type from parameter: {tip_type}")

        print("Will click on the Bill field")
        self.click(self.BILL_FIELD)
        print("Will enter bill value into the Bill field")
        self.type(self.BILL_FIELD, bill)
        print("Entered the bill value into the Bill field - will click on the People field")
        self.click(self.PEOPLE_FIELD)
        print("Clicked on the People field - will enter the People value")
        self.type(self.PEOPLE_FIELD, num_of_people)
        print("Entered the number of people - will click on the Tip field")

        if tip_format == "%":
            print("The tip format is % - will click on the % radio button")
            self.click(self.TIP_PERCENTAGE_FORMAT)
            print("Clicked on the % radio button")
        elif tip_format == "Value":
            print("The tip format is 'Value' - will click on the 'Value' radio button")
            self.click(self.TIP_VALUE_FORMAT)
            print("Clicked on the 'Value' radio button")

        print("Will click on the Tip field")
        self.click(self.TIP_FIELD)
        print("Clicked on the Tip field - will click on the Clear button")
        self.click(self.CLEAR_BUTTON)
        print("Clicked on the Clear button - will click on the Tip field")
        self.click(self.TIP_FIELD)
        print("Clicked on the Tip field - will enter the Tip value into the Tip field")
        self.type(self.TIP_FIELD, tip)

        if tip_format == "%":
            print("Entered the tip value into the Tip field - will click on the Equal button")
            self.click(self.EQUAL_BTN)
            print("Clicked on the Equal button - will click on the Tax field")
        elif tip_format == "Value":
            print("Entered the tip value into the Tip field - will click on the Checkmark button")
            self.click(self.CHECK_MARK_BUTTON)
            print("Clicked on the Checkmark button - will click on the Tax field")

        if tax_format == "%":
            print("The tip format is % - will click on the % radio button")
            self.click(self.TAX_PERCENTAGE_FORMAT)
            print("Clicked on the % radio button")
        elif tax_format == "Value":
            print("The tip format is 'Value' - will click on the 'Value' radio button")
            self.click(self.TAX_VALUE_FORMAT)
            print("Clicked on the 'Value' radio button")

        self.click(self.TAX_FIELD)
        print("Clicked on the Tax field - will enter the Tax amount value")
        self.type(self.TAX_FIELD, tax)
        print("Entered the tax value in to the tax field - will click on the '=' icon")

        if tax_format == "%":
            print("Entered the tax value into the Tax field - will click on the Equal button")
            self.click(self.EQUAL_BTN)
            print("Clicked on the Equal button - will capture the output")
        elif tax_format == "Value":
            print("Entered the tax value into the Tax field - will click on the Checkmark button")
            self.click(self.CHECK_MARK_BUTTON)
            print("Clicked on the Checkmark button - will capture the output")

        return float(self.find(self.TOTAL).text), float(self.find(self.TOTAL_PER_PERSON).text), float(self.find(self.TIP).text), float(self.find(self.TIP_PER_PERSON).text)

