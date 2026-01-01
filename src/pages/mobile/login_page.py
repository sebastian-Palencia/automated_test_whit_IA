from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MobileLoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)
        
    USER_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    PASS_FIELD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Tap to login with given credentials")
    PRODUCT_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")

    def is_login_page(self):
        return self.wait.until(EC.presence_of_element_located(self.USER_FIELD)).is_displayed()

    def enter_credentials(self, usuario, password):
        self.wait.until(EC.presence_of_element_located(self.USER_FIELD)).send_keys(usuario)
        self.driver.find_element(*self.PASS_FIELD).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def is_login_successful(self):
        try:
            return self.wait.until(EC.presence_of_element_located(self.PRODUCT_TITLE)).is_displayed()
        except Exception:
            return False