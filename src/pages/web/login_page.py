from selenium.webdriver.common.by import By

class LoginPage:
    """Page Object for the Selenium Login Page"""

    def __init__(self, driver):
        self.driver = driver

    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def enter_username(self, user):
        """Enters the username into the input field."""
        self.driver.find_element(*self.USERNAME_INPUT).clear()
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(user)

    def enter_password(self, pwd):
        """Enters the password into the input field."""
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(pwd)

    def click_login(self):
        """Clicks the login button."""
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login_with_credentials(self, user, pwd):
        """
        Logs in with the given credentials.
        
        :param user: Username to login with
        :param pwd: Password to login with
        """
        self.enter_username(user)
        self.enter_password(pwd)
        self.click_login()
