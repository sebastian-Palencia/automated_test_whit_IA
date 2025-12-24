Feature: Login Validation
  As a user of the SauceDemo website
  I want to receive error messages when I try to log in with invalid credentials
  So that I know why I cannot access my account

  Scenario Outline: Invalid Login Attempts
    Given I access the SauceDemo login page "https://www.saucedemo.com/"
    When I enter the username "<username>" and the password "<password>"
    And I click the login button
    Then I should see an error message "<error_message>"

    Examples:
      | username        | password     | error_message                                                             |
      | locked_out_user | secret_sauce | Epic sadface: Sorry, this user has been locked out.                       |
      | standard_user   | wrong_pass   | Epic sadface: Username and password do not match any user in this service |
      |                 | secret_sauce | Epic sadface: Username is required                                        |
      | standard_user   |              | Epic sadface: Password is required                                        |
