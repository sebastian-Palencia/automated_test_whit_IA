from behave import given, when, then
from src.pages.mobile.inventory_page import InventoryPage
from src.pages.mobile.login_page import MobileLoginPage
@given('I access the Swag Labs mobile app')
def step_impl(context):
    context.mobile_inventory_page = InventoryPage(context.driver)
    context.mobile_inventory_page.is_inventory_page()


@when('I click the slider bar on the mobile device')
def step_impl(context):
    context.mobile_inventory_page.click_menu_slider()

@when('I click the login button on the slider bar on the mobile device')
def step_impl(context):
    context.mobile_inventory_page.click_login_button()

@when('I should see the login page on the mobile device')
def step_impl(context):
    context.login_page = MobileLoginPage(context.driver)
    context.login_page.is_login_page()

@when('I enter the username {username} and password {password} on the mobile device')
def step_impl(context, username, password):
    context.login_page.enter_credentials(username, password)
    
@then('I should see the products screen in the mobile app')
def step_impl(context):
    assert context.login_page.is_login_successful()

@when('I click the login button on the mobile device')
def step_impl(context):
    context.login_page.click_login()

@then('I should NOT see the products screen in the mobile app')
def step_impl(context):
    assert not context.login_page.is_login_successful(), "Expected NOT to see products screen in the mobile app"