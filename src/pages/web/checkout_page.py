from selenium.webdriver.common.by import By

class CheckoutPage:
    """Page Object for the Checkout Page"""

    def __init__(self, driver):
        self.driver = driver

    # Locators
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    ZIP_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def enter_shipping_info(self, first_name, last_name, zip_code):
        """Enters shipping information."""
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)
        self.driver.find_element(*self.ZIP_INPUT).send_keys(zip_code)

    def click_continue(self):
        """Clicks the continue button."""
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def click_finish(self):
        """Clicks the finish button."""
        self.driver.find_element(*self.FINISH_BUTTON).click()
    
    def get_confirmation_message(self):
        """Returns the order confirmation message."""
        return self.driver.find_element(*self.COMPLETE_HEADER).text
