Feature: Purchase Flow
  As a logged-in user of SauceDemo
  I want to be able to purchase products
  So that I can receive my order

  Scenario: Successful Purchase with multiple items
    Given I access the SauceDemo login page "https://www.saucedemsaxasxo.com/"
    When I enter the username "standard_user" and the password "secret_saucejojijo"
    And I click the login button
    When I add the following items to the cart:
      | item_name             |
      | Sauce Labs Backpackwe |
      | Sauce Labs Bike Light |
    And I go to the shopping cart
    And I search for the checkout button and clicking it
    And I enter my shipping information:
      | first_name | last_name | zip_code |
      | John       | Doe       |    12345 |
    And I click the continue button
    And I click the finish button
    Then I should see the order confirmation with message "Thank you for your order!"
