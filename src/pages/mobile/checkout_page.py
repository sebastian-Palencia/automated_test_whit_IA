from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MobileCheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    # --- ELEMENTOS DE ENVÍO (SHIPPING) ---
    # Cambiamos el nombre para que sea único
    SHIPPING_FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
    ADDRESS_LINE1_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
    ADDRESS_LINE2_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address2ET")
    CITY_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")  
    STATE_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/stateET")
    ZIP_CODE_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
    COUNTRY_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
    CONTINUE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Saves user info for checkout")

    # --- ELEMENTOS DE PAGO (PAYMENT) ---
    # Cambiamos el nombre para que sea único
    PAYMENT_FULL_NAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    CARD_NUMBER_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    CARD_EXPIRY_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
    CARD_CVV_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")

    REVIEW_ORDER_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Saves payment info and launches screen to review checkout data")
    PLACE_ORDER_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Completes the process of checkout")

    CONFIRMATION_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")

    def enter_shipping_info(self, full_name, address_line1, address_line2, city, state, zip_code, country):

        self.wait.until(EC.presence_of_element_located(self.SHIPPING_FULL_NAME)).send_keys(full_name)
        
        self.driver.find_element(*self.ADDRESS_LINE1_FIELD).send_keys(address_line1)
        self.driver.find_element(*self.ADDRESS_LINE2_FIELD).send_keys(address_line2)
        
        self.driver.find_element(*self.CITY_FIELD).send_keys(city)
        self.driver.find_element(*self.STATE_FIELD).send_keys(state)
        self.driver.find_element(*self.ZIP_CODE_FIELD).send_keys(zip_code)
        self.driver.find_element(*self.COUNTRY_FIELD).send_keys(country)
        


    def enter_payment_info(self, full_name, card_number, card_expiry, card_cvv):
        self.wait.until(EC.presence_of_element_located(self.PAYMENT_FULL_NAME)).send_keys(full_name)
        
        self.driver.find_element(*self.CARD_NUMBER_FIELD).send_keys(card_number)
        self.driver.find_element(*self.CARD_EXPIRY_FIELD).send_keys(card_expiry)
        self.driver.find_element(*self.CARD_CVV_FIELD).send_keys(card_cvv)
        

    def click_continue(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()

    def click_review_order(self):
        self.wait.until(EC.element_to_be_clickable(self.REVIEW_ORDER_BUTTON)).click()

    def click_place_order(self):
        self.wait.until(EC.element_to_be_clickable(self.PLACE_ORDER_BUTTON)).click()

    def get_confirmation_message(self):
        return self.wait.until(EC.presence_of_element_located(self.CONFIRMATION_TITLE)).text
