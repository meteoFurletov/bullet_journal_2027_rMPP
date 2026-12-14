# Manual checklist for balka/008-monthly-calendar/spec.md.
# Nikita makes these checks by hand on the device. They have not been run.

Feature: The monthly calendar works on Paper Pro
  A day's box is 21 mm wide. The PDF cannot show whether that is enough to write in
  or whether the day numbers are easy to tap.

  Background:
    Given the whole built journal is loaded on Paper Pro
    And I hold the tablet at writing distance

  Scenario: The shape of the month shows at a glance
    When I open the page "August" Monthly Log
    Then I can point to the first Monday and to every weekend without counting days

  Scenario: A short entry fits under its number
    When I open the page "August" Monthly Log
    And I write "Dentist 15:00" under the number "12" in my usual hand
    Then the entry stays inside the box of the 12th
    And I can read it at writing distance

  Scenario: Entries stay with their day without vertical rules
    When I open the page "August" Monthly Log
    And I write a short entry in each box from the 9th to the 15th
    Then I can tell which day each entry belongs to

  Scenario: A day number opens its page at the first tap
    When I open the page "August" Monthly Log
    And I tap the day numbers "1", "2", "12", "19", and "31" with a finger, returning after each
    Then each tap opens the daily page of that day
    And no tap opens the page of a neighbouring day

  Scenario: Writing in a box does not open a daily page
    When I open the page "August" Monthly Log
    And I write beside and under the number "12" with the pen
    Then the journal stays on the page "August" Monthly Log

  Scenario: A goal fits its space
    When I open the page "August" Monthly Log
    And I write a goal of six words beside the number "1" under "Goals"
    Then the goal stays in its three rows and does not reach the number "2"

  Scenario: The goals are in view while I write in the calendar
    When I open the page "February" Monthly Log
    And I write an entry in the box of the 1st
    Then I can read "Goals" and the three goal numbers without moving the page

  Scenario: The open rows above Goals do not look like a fault
    When I open the page "February" Monthly Log
    Then the eight open rows between the calendar and "Goals" read as free space, not as a missing week
