from behave import when, then
from src.pages.mobile.inventory_page import InventoryPage
from src.pages.mobile.product_page import MobileProductPage
from src.pages.mobile.cart_page import MobileCartPage
from src.pages.mobile.checkout_page import MobileCheckoutPage


@when('I click the product "{item_name}"')
def step_impl_click_product_mobile(context, item_name):
    context.mobile_inventory_page = InventoryPage(context.driver)
    context.mobile_inventory_page.click_product(item_name)

@when('I click the add to cart button on the mobile device')
def step_impl_add_to_cart_mobile(context):
    context.mobile_product_page = MobileProductPage(context.driver)
    context.mobile_product_page.click_add_to_cart()

@when('I click the catalog button on the mobile device')
def step_impl_click_catalog_mobile(context):
    context.mobile_inventory_page.click_catalog_button()


@when('I go to the shopping cart on the mobile device')
def step_impl_go_to_cart_mobile(context):
    context.mobile_inventory_page.go_to_cart()

@when('I click the checkout button on the mobile device')
def step_impl_click_checkout_mobile(context):
    context.mobile_cart_page = MobileCartPage(context.driver)
    context.mobile_cart_page.click_checkout()

@when('I enter my shipping information on the mobile device:')
def step_impl_enter_shipping_info_mobile(context):
    context.mobile_checkout_page = MobileCheckoutPage(context.driver)
    for row in context.table:
        context.mobile_checkout_page.enter_shipping_info(
            full_name=row['full_name'],
            address_line1=row['address_line1'],
            address_line2=row['address_line2'],
            city=row['city'],
            state=row['state'],
            zip_code=row['zip_code'],
            country=row['country']
        )
@when('I click the continue button on the mobile device')
def step_impl_click_continue_mobile(context):
    context.mobile_checkout_page.click_continue()
    
@when('I enter the payment information on the mobile device:')
def step_impl_enter_payment_info_mobile(context):
    if not hasattr(context, 'mobile_checkout_page'):
        context.mobile_checkout_page = MobileCheckoutPage(context.driver)
    for row in context.table:
        context.mobile_checkout_page.enter_payment_info(
            full_name=row['full_name'],
            card_number=row['card_number'],
            card_expiry=row['card_expiry'],
            card_cvv=row['card_cvv']
        )

@when('I click the review order button on the mobile device')
def step_impl_click_review_mobile(context):
    context.mobile_checkout_page.click_review_order()

@when('I click the place order button on the mobile device')
def step_impl_click_place_order_mobile(context):
    context.mobile_checkout_page.click_place_order()

@then('I should see the order confirmation with message "{message}" on the mobile device')
def step_impl_verify_order_mobile(context, message):
    if not hasattr(context, 'mobile_checkout_page'):
        context.mobile_checkout_page = MobileCheckoutPage(context.driver)
    confirmation_message = context.mobile_checkout_page.get_confirmation_message()
    assert message.lower() in confirmation_message.lower(), \
        f"Expected confirmation message sequence '{message}', but found '{confirmation_message}'"
