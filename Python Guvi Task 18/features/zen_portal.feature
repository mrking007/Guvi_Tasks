Feature: Zen Portal login and logout
  As a Zen Portal user
  I want to log in and out safely
  So that I can access my learning portal

  Scenario: Login with valid credentials
    Given the Zen Portal login page is open
    When I sign in with my saved valid credentials
    Then the Zen Portal dashboard should open

  Scenario: Login with invalid credentials
    Given the Zen Portal login page is open
    When I sign in with "invalid.user@example.com" and "wrong-password"
    Then an authentication error should be displayed

  Scenario: Username and password inputs are available
    Given the Zen Portal login page is open
    Then the username and password inputs should be visible and enabled

  Scenario: Sign in button accepts a click
    Given the Zen Portal login page is open
    When I click the Sign in button with empty fields
    Then the login form should remain visible

  Scenario: Logout returns to the login page
    Given the Zen Portal login page is open
    When I sign in with my saved valid credentials
    And I log out of the Zen Portal
    Then the Zen Portal login page should be visible
