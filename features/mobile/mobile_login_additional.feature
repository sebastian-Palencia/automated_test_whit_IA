@mobile
Feature: Additional mobile login scenarios
  As a mobile user
  I want to validate login edge cases
  So that the app handles invalid input correctly

  Scenario: Invalid login with wrong password
    Given I access the Swag Labs mobile app
    When I click the slider bar on the mobile device
    And I click the login button on the slider bar on the mobile device
    When I should see the login page on the mobile device
    When I enter the username "alice@example.com" and password "wrongpass" on the mobile device
    When I click the login button on the mobile device
    Then I should NOT see the products screen in the mobile app

  Scenario: Empty credentials on mobile
    Given I access the Swag Labs mobile app
    When I click the slider bar on the mobile device
    And I click the login button on the slider bar on the mobile device
    When I should see the login page on the mobile device
    When I enter the username "" and password "" on the mobile device
    When I click the login button on the mobile device
    Then I should NOT see the products screen in the mobile app

  Scenario: Locked out user attempt (mobile)
    Given I access the Swag Labs mobile app
    When I click the slider bar on the mobile device
    And I click the login button on the slider bar on the mobile device
    When I should see the login page on the mobile device
    When I enter the username "locked_out_user" and password "secret_sauce" on the mobile device
    When I click the login button on the mobile device
    Then I should NOT see the products screen in the mobile app
