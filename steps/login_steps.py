from behave import given, when, then
from src.pages.web.login_page import LoginPage
from src.pages.web.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

@given('I access the SauceDemo login page "{url}"')
def step_impl(context, url):
    context.driver.get(url)
    context.login_page = LoginPage(context.driver)

@when('I enter the username "{user}" and the password "{password}"')
def step_impl(context, user, password):
    context.login_page.enter_username(user)
    context.login_page.enter_password(password)

@when('I click the login button')
def step_impl(context):
    context.login_page.click_login()

@then('I should be redirected to the products page')
def step_impl(context):
    context.inventory_page = InventoryPage(context.driver)

    assert context.inventory_page.is_on_products_page(), \
        f"Expected to be on products page (inventory.html), but was on: {context.inventory_page.get_current_url()}"

    title_text = context.inventory_page.get_title_text()
    assert title_text.upper() == "PRODUCTS", \
        f"Expected title 'PRODUCTS', but found '{title_text}'"
    