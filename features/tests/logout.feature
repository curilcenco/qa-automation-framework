 Feature: Authentication - Logout

   Background:
        Given The user opens the login page

    Scenario: User logout
        When The user logs in with valid credentials
        And User clicks Menu
        And The user logs out
        Then User is logged out