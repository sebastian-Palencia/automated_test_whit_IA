from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def enter_username(self, user):
        self.driver.find_element(*self.USERNAME_INPUT).clear()
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(user)

    def enter_password(self, pwd):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(pwd)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login_with_credentials(self, user, pwd):
        self.enter_username(user)
        self.enter_password(pwd)
        self.click_login()
