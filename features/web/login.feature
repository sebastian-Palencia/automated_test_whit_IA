Feature: Login Functionality
  As a user of the SauceDemo website
  I want to be able to log in with my account
  So that I can access the products page

  Scenario: Successful Login
    Given I access the SauceDemo login page "https://www.saucedemo.com/"
    When I enter the username "standard_user" and the password "secret_saucedscdscsdc"
    And I click the login button
    Then I should be redirected to the products page
