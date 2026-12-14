# Manual checklist for balka/007-atelier-style/spec.md.
# Nikita makes these checks by hand on the device. They have not been run.

Feature: The Atelier style holds up on Paper Pro
  Paper Pro mutes colour and can break up thin strokes.
  The style is accepted only after these checks pass on the device.

  Background:
    Given the whole built journal is loaded on Paper Pro
    And I hold the tablet at writing distance

  Scenario: The header rule reads as terracotta
    When I open the page "Project 1" board
    Then the header rule looks terracotta, not grey or brown
    And it looks different from the grey rules of the board
    And it is a solid line with no speckle

  Scenario Outline: The thin strokes of a Caslon title are whole
    When I open the page "<page>"
    Then no stroke of the title "<title>" is broken or missing

    Examples:
      | page                | title               |
      | Months & Weeks      | Months & Weeks      |
      | Week 53 Action Plan | Week 53 Action Plan |
      | January 1st         | January 1st         |

  Scenario: The 26-point notes are easy to read
    When I open the page "October" Monthly Log
    Then I can read both note lines without bringing the tablet closer
    And the line "Keep goals gentle. If October gets heavy, one finished goal is a good month. You're doing fine." stays inside the content columns

  Scenario: The smallest marks are easy to read
    When I open the page "Days", January – June
    Then I can read every weekday initial and every calendar week number

  Scenario: A link looks different from information
    When I open the page "January 1st"
    Then "Week 53" and "January" in the subtitle look darker and heavier than "Friday"
    And I can tell which words to tap without trying them

  Scenario: Warm ink stays crisp
    When I open the page "January" Monthly Log
    Then the edges of the day numbers and the heading "Goals" are as crisp as in the current journal

  Scenario: Warm grey looks grey
    When I open the page "January" Monthly Log
    Then the dots and the week rules look grey, with no colour speckle
    And the dots are easy to see but quieter than the text

  Scenario: Pages refresh as fast as before
    Given the current journal is also on the tablet
    When I turn ten pages and tap five links in each journal
    Then the Atelier journal is no slower than the current journal
    And it flashes no more than the current journal
