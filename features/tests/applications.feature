Feature: Job Apply

  Background:
    Given The user opens the login page
    When The user logs in with valid credentials
    When The user searches for job "qa manual" in "USA"

  Scenario Outline: User can apply for job
    When Find Easy Apply
    And Baseline check
    And Apply Job
    And Cover letter insert
    And Submit
    Then Job Applied be displayed

    Examples:
      | run |
      | 1   |
      | 2   |
      | 3   |
      | 4   |
      | 5   |

