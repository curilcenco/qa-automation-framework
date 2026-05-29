Feature: Job Search

  Background:
    Given The user opens the login page
    When The user logs in with valid credentials

  Scenario Outline: User searches for different jobs
    When The user searches for job "<title>" in "<location>"
    Then Search results should be displayed

    Examples:
      | title        | location  |
      | QA Engineer  | Florida  |
      | QA Automation engineer  | Remote   |