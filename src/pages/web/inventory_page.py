from selenium.webdriver.common.by import By

class InventoryPage:
    """Page Object for the Inventory/Products Page"""

    def __init__(self, driver):
        self.driver = driver

    # Locators
    TITLE_SPAN = (By.CLASS_NAME, "title")
    ERROR_SPAN = (By.CSS_SELECTOR, "h3[data-test='error']")

    def get_current_url(self):
        """Returns the current page URL."""
        return self.driver.current_url

    def get_title_text(self):
        """Returns the text of the page title."""
        return self.driver.find_element(*self.TITLE_SPAN).text

    def is_on_products_page(self):
        """Checks if the user is on the products page based on URL."""
        return "inventory.html" in self.get_current_url()
    
    def get_error_message(self):
        """Return the text of error"""
        return self.driver.find_element(*self.ERROR_SPAN).text