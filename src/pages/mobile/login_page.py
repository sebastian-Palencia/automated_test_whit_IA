from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MobileLoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)
        
    USER_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASS_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    PRODUCT_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']")

    # --- ACCIONES ---
    def ingresar_credenciales(self, usuario, password):
        self.wait.until(EC.presence_of_element_located(self.USER_FIELD)).send_keys(usuario)
        self.driver.find_element(*self.PASS_FIELD).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def es_login_exitoso(self):
        # Si aparece el título de productos, el login sirvió
        return self.wait.until(EC.presence_of_element_located(self.PRODUCT_TITLE)).is_displayed()