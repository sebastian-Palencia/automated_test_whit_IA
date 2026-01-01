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
    CATALOG_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@resource-id=\"com.saucelabs.mydemoapp.android:id/itemTV\" and @text=\"Catalog\"]")
    CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Displays number of items in your cart")

    def is_inventory_page(self):
        return self.wait.until(EC.presence_of_element_located(self.INVENTORY_TITLE)).is_displayed()

    def click_menu_slider(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_SLIDER_BUTTON)).click()

    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def click_catalog_button(self):
        self.wait.until(EC.element_to_be_clickable(self.CATALOG_BUTTON)).click()

    def click_product(self, item_number):
        locator = (AppiumBy.XPATH, f"(//android.widget.ImageView[@content-desc=\"Product Image\"])[{item_number}]")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_BUTTON)).click()