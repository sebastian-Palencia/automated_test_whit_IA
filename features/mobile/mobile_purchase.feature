@mobile @mobile_purchase
Feature: Purchase Flow on Mobile App
    As a logged-in user of the Swag Labs mobile app
    I want to be able to purchase products
    So that I can receive my order on my mobile device

  Scenario: Successful Purchase on Mobile App
    Given I access the Swag Labs mobile app
    When I click the slider bar on the mobile device
    And I click the login button on the slider bar on the mobile device
    When I enter the username "bod@example.com" and password "10203040" on the mobile device
    And I click the login button on the mobile device
    Then I should see the products screen in the mobile app
    When I click the product "1"
    And I click the add to cart button on the mobile device
    And I click the add to cart button on the mobile device
    When I click the slider bar on the mobile device
    And I click the catalog button on the mobile device
    When I go to the shopping cart on the mobile device
    And I click the checkout button on the mobile device
    When I enter my shipping information on the mobile device:
      | full_name | address_line1 | address_line2 | city      | state        | zip_code | country  |
      | John      | calle123      | calle234      | bogota    | Cundinamarca | 110111   | Colombia |
    When I click the continue button on the mobile device
    When I enter the payment information on the mobile device:
      | full_name | card_number | card_expiry | card_cvv |
      | John Doe  | 1234567890  | 12/25       | 123    |
    And I click the review order button on the mobile device
    And I click the place order button on the mobile device
    Then I should see the order confirmation with message "Checkout Complete" on the mobile device
