# Every scenario needs a unique @AC-nnn tag. QA tests must reference these tags.
Feature: <feature name>

  @AC-001
  Scenario: <happy path>
    Given <starting state>
    When <user action>
    Then <observable result>

  @AC-002
  Scenario: <error case>
    Given <starting state>
    When <something fails>
    Then <user sees a clear message and can retry>

  @AC-003
  Scenario: <offline or empty state>
    Given <starting state>
    When <condition>
    Then <expected behaviour>
