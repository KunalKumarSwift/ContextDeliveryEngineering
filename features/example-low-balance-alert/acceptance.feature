# EXAMPLE (synthetic). Every scenario has a unique @AC-nnn tag. QA tests must reference these tags.
Feature: Low balance alert

  @AC-001
  Scenario: Customer sets a valid threshold
    Given a signed-in customer with a chequing account and no alert
    When they turn the alert on and enter a threshold of 250.00 dollars
    Then the app saves the setting
    And shows a confirmation that the alert is on at 250.00 dollars

  @AC-002
  Scenario: Threshold below the minimum is rejected
    Given a signed-in customer on the Low balance alert screen
    When they enter a threshold of 0.00 dollars
    Then the app shows a message that the threshold must be at least 1.00 dollar
    And nothing is saved

  @AC-003
  Scenario: Threshold above the maximum is rejected
    Given a signed-in customer on the Low balance alert screen
    When they enter a threshold of 100000.01 dollars
    Then the app shows a message that the threshold must be at most 100000.00 dollars
    And nothing is saved

  @AC-004
  Scenario: Changing the threshold replaces the old one
    Given a customer with an alert set at 250.00 dollars
    When they change the threshold to 400.00 dollars
    Then only one alert exists for that account
    And its threshold is 400.00 dollars

  @AC-005
  Scenario: Notification is sent once when the balance crosses below the threshold
    Given a customer with an alert at 250.00 dollars and a balance of 300.00 dollars
    When the balance falls to 240.00 dollars
    Then one push notification is sent
    And it shows the account nickname and no balance or account number

  @AC-006
  Scenario: No repeat notification while the balance stays below
    Given a customer who was notified at a balance of 240.00 dollars
    When the balance falls further to 200.00 dollars
    Then no additional notification is sent

  @AC-007
  Scenario: Alert re-arms after the balance recovers
    Given a customer who was notified and whose balance has since risen to 260.00 dollars
    When the balance falls to 249.00 dollars
    Then one new push notification is sent

  @AC-008
  Scenario: Turning the alert off stops notifications
    Given a customer with an active alert
    When they turn the alert off
    Then no notification is sent when the balance falls below the old threshold

  @AC-009
  Scenario: Device notifications are disabled
    Given a customer whose device notification permission is off
    When they turn the alert on and save a threshold
    Then the setting is saved
    And the app explains how to enable notifications in device settings

  @AC-010
  Scenario: Save fails because the network is offline
    Given a customer with no network connection
    When they try to save a threshold
    Then the app shows an offline message and keeps the entered value
    And lets the customer retry
