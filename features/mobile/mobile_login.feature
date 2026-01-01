@mobile
Feature: Login app mobile Swag Labs
    As a user of the Swag Labs mobile app
    I want to log in using valid credentials
    So that I can access my account on my mobile device

  Scenario: Successful Login on Mobile App
    Given I access the Swag Labs mobile app
    When I click the slider bar on the mobile device
    And I click the login button on the slider bar on the mobile device
    When I should see the login page on the mobile device
    When I enter the username "bod@example.com" and password "10203040" on the mobile device
    When I click the login button on the mobile device
    Then I should see the products screen in the mobile app