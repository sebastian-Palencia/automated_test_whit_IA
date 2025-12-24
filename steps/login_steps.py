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

@then('I should see an error message "{error_message}"')
def step_impl(context, error_message):
    context.inventory_page = InventoryPage(context.driver)

    actual_message = context.inventory_page.get_error_message()
    assert actual_message == error_message, \
        f"Error incorrecto: Esperaba '{error_message}' pero obtuve '{actual_message}'"

@when('I enter the username "" and the password "{password}"')
def step_impl_username_empty(context, password):
    context.login_page.enter_username("")
    context.login_page.enter_password(password)

@when('I enter the username "{user}" and the password ""')
def step_impl_password_empty(context, user):
    context.login_page.enter_username(user)
    context.login_page.enter_password("")

@when('I enter the username "" and the password ""')
def step_impl_both_empty(context):
    context.login_page.enter_username("")
    context.login_page.enter_password("")