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

    def add_item_to_cart(self, item_name):
        """Adds a specific item to the cart by its name."""
        item_slug = item_name.lower().replace(" ", "-")
        add_to_cart_button_id = f"add-to-cart-{item_slug}"
        self.driver.find_element(By.ID, add_to_cart_button_id).click()
        
    def go_to_cart(self):
        """Navigates to the shopping cart."""
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()