from behave import when, then
from src.pages.web.inventory_page import InventoryPage
from src.pages.web.cart_page import CartPage
from src.pages.web.checkout_page import CheckoutPage


@when('I add the following items to the cart:')
def step_impl_add_items(context):
    context.inventory_page = InventoryPage(context.driver)
    for row in context.table:
        item_name = row['item_name']
        context.inventory_page.add_item_to_cart(item_name)

@when('I go to the shopping cart')
def step_impl_go_to_cart(context):
    context.inventory_page.go_to_cart()

@when('I search for the checkout button and clicking it')
def step_impl_click_checkout(context):
    context.cart_page = CartPage(context.driver)
    context.cart_page.click_checkout()

@when('I enter my shipping information:')
def step_impl_enter_shipping_info(context):
    context.checkout_page = CheckoutPage(context.driver)
    for row in context.table:
        context.checkout_page.enter_shipping_info(
            first_name=row['first_name'],
            last_name=row['last_name'],
            zip_code=row['zip_code']
        )

@when('I click the continue button')
def step_impl_click_continue(context):
    context.checkout_page.click_continue()

@when('I click the finish button')
def step_impl_click_finish(context):
    context.checkout_page.click_finish()

@then('I should see the order confirmation with message "{message}"')
def step_impl_verify_order(context, message):
    confirmation_message = context.checkout_page.get_confirmation_message()
    assert confirmation_message == message, \
        f"Expected confirmation message '{message}', but found '{confirmation_message}'"
