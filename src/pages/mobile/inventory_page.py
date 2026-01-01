from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    INVENTORY_TITLE = (AppiumBy.ACCESSIBILITY_ID, "title")
    MENU_SLIDER_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")

    def is_inventory_page(self):
            return self.wait.until(EC.presence_of_element_located(self.INVENTORY_TITLE)).is_displayed()

    def click_menu_slider(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_SLIDER_BUTTON)).click()

    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()