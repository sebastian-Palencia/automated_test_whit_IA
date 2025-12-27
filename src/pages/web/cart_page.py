from selenium.webdriver.common.by import By

class CartPage:
    """Page Object for the Cart Page"""

    def __init__(self, driver):
        self.driver = driver

    # Locators
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def click_checkout(self):
        """Clicks the checkout button."""
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
