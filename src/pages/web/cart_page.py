from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    CHECKOUT_BUTTON = (By.ID, "checkout")

    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
