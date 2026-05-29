Feature: Authentication - Login

   Background:
       Given The user opens the main page

    Scenario: User login
        Given The user opens the login page
        When The user logs in with valid credentials
        Then User is authenticated

