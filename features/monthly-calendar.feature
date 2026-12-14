# Manual checklist for balka/008-monthly-calendar/spec.md.
# The repository has no scenario runner. These scenarios have not been run.

Feature: The Monthly Log shows the month as a calendar
  Each month has one page with seven day columns, Monday to Sunday, and one row of boxes for each week.
  The three goals stay on the page, below the calendar.
  "The cell at column 8" is the cell whose left edge is dot column 8.

  Background:
    Given the journal is built with "python3 preview/journal_preview.py bujo-2027.pdf"
    And "the journal before this change" is the same build from commit 24b6ad7

  # The calendar

  Scenario: Each month has one Monthly Log
    Then pages 7 to 18 of the journal are the Monthly Logs, titled "January" to "December" in order
    And no other page has a month name alone as its title

  Scenario: Weekday initials head the seven day columns
    When I open the page "January" Monthly Log
    Then cell row 5 holds the initials "M", "T", "W", "T", "F", "S", "S", in that order
    And they are centred in the cells at columns 2, 5, 8, 11, 14, 17, and 20
    And each is set in Lexend Regular at 26 points in #6F665A
    And no other weekday initial is on the page

  Scenario Outline: A month has one row of boxes for each week
    When I open the page "<month>" Monthly Log
    Then the day numbers are on <weeks> cell rows, three rows apart, starting on cell row 6
    And the last of those is cell row <last row>

    Examples:
      | month     | weeks | last row |
      | January   | 5     | 18       |
      | February  | 4     | 15       |
      | March     | 5     | 18       |
      | April     | 5     | 18       |
      | May       | 6     | 21       |
      | June      | 5     | 18       |
      | July      | 5     | 18       |
      | August    | 6     | 21       |
      | September | 5     | 18       |
      | October   | 5     | 18       |
      | November  | 5     | 18       |
      | December  | 5     | 18       |

  Scenario Outline: A day's number is in the top-left cell of its box
    When I open the page "<month>" Monthly Log
    Then the day number "<day>" is centred in the cell at column <column> on cell row <row>
    And it is set in Lexend Medium at 34 points in #2B2620

    Examples:
      | month    | day | weekday   | column | row |
      | January  | 1   | Friday    | 14     | 6   |
      | January  | 4   | Monday    | 2      | 9   |
      | January  | 13  | Wednesday | 8      | 12  |
      | January  | 31  | Sunday    | 20     | 18  |
      | February | 1   | Monday    | 2      | 6   |
      | February | 28  | Sunday    | 20     | 15  |
      | May      | 1   | Saturday  | 17     | 6   |
      | May      | 31  | Monday    | 2      | 21  |
      | August   | 1   | Sunday    | 20     | 6   |
      | August   | 2   | Monday    | 2      | 9   |
      | August   | 12  | Thursday  | 11     | 12  |
      | August   | 31  | Tuesday   | 5      | 21  |
      | December | 31  | Friday    | 14     | 18  |

  Scenario Outline: Every day of the month is on the calendar once
    When I open the page "<month>" Monthly Log
    Then the calendar shows each number from 1 to <days> once
    And it shows no other day number

    Examples:
      | month    | days |
      | January  | 31   |
      | February | 28   |
      | April    | 30   |
      | August   | 31   |

  Scenario: Boxes for days outside the month are empty
    When I open the page "August" Monthly Log
    Then the first week row holds only the number "1", in the Sunday column
    And the last week row holds only the numbers "30" and "31", in the Monday and Tuesday columns
    And the other eleven boxes of those two rows hold no text and no link

  Scenario Outline: A rule runs above each week and below the last
    When I open the page "<month>" Monthly Log
    Then warm grey rules run on dot rows <dot rows>
    And each runs from dot column 2 to dot column 23
    And each is #9C9488 and 2 points wide
    And the page has no other rule except the header rule

    Examples:
      | month    | dot rows                 |
      | February | 6, 9, 12, 15, 18         |
      | January  | 6, 9, 12, 15, 18, 21     |
      | August   | 6, 9, 12, 15, 18, 21, 24 |

  Scenario: A day's box leaves eight cells for writing
    When I open the page "January" Monthly Log
    Then the box of the 13th runs from dot column 8 to dot column 11 and from dot row 12 to dot row 15
    And the box holds the number "13" in its top-left cell
    And the other eight cells of the box hold only dots

  Scenario: The weeks in the subtitle are the rows of the calendar
    When I open the page "August" Monthly Log
    Then the subtitle reads "2027 · Weeks 30 31 32 33 34 35 · Future Log"
    And the calendar has six week rows
    And the week link "30" opens "Week 30 Action Plan", the week of the first row
    And the week link "35" opens "Week 35 Action Plan", the week of the sixth row
    And no week number is printed in the calendar

  # Links

  Scenario Outline: A day's number opens its daily page
    When I open the page "<month>" Monthly Log
    And I tap the day number "<day>"
    Then the page "<daily page>" opens

    Examples:
      | month    | day | daily page    |
      | January  | 1   | January 1st   |
      | February | 28  | February 28th |
      | August   | 1   | August 1st    |
      | August   | 31  | August 31st   |
      | December | 31  | December 31st |

  Scenario: A day's tap area is two cells wide and centred on its number
    When I open the page "January" Monthly Log
    Then the tap area of the day number "13" is 63 points tall and 126 points wide
    And it runs from dot column 7.5 to dot column 9.5
    And it runs from dot row 12 to dot row 13

  Scenario: No two tap areas on the calendar touch
    Then on every Monthly Log, the tap areas of two neighbouring days in a week are 63 points apart
    And the tap areas of two neighbouring weeks are 126 points apart
    And no day tap area overlaps another tap area

  Scenario: Only the day numbers can be tapped below the header
    When I open the page "January" Monthly Log
    Then the page has 40 links: 3 global links, 5 weeks, "Future Log", and 31 days
    And the weekday initials, "Goals", and the goal numbers are not links

  # Goals

  Scenario Outline: Goals is in the same place in every month
    When I open the page "<month>" Monthly Log
    Then the heading "Goals" starts on dot column 2 in cell row 26
    And it is set in Lexend SemiBold at 40 points in #2B2620
    And cell rows <open rows> hold only dots

    Examples:
      | month    | open rows |
      | February | 18 to 25  |
      | January  | 21 to 25  |
      | August   | 24 to 25  |

  Scenario: The three goals sit side by side
    When I open the page "August" Monthly Log
    Then the numbers "1", "2", and "3" are on cell row 27
    And they are centred in the cells at columns 2, 9, and 16
    And each is set in Lexend Regular at 34 points in #6F665A

  Scenario: The goals have three open rows and a blank row beneath
    When I open the page "August" Monthly Log
    Then cell rows 27 to 29 hold only dots and the three goal numbers
    And cell row 30 holds only dots
    And the two note lines are on cell rows 31 and 32

  # Notes

  Scenario Outline: Three notes say to write under the date
    When I open the page "<month>" Monthly Log
    Then the first note line reads "<line>"

    Examples:
      | month   | line                                                                                    |
      | January | Log events and deadlines under their date. Keep it short: future you only needs a hook. |
      | July    | Summer pages can be lighter. A word under the date is still a record of the day.        |
      | August  | Summer days can have short entries. A word or two under the date is still a record.     |

  Scenario: No other note changes
    Then "preview/notes.py" differs from the file in commit 24b6ad7 in lines 24, 36, and 38 only
    And "preview/page-notes.md" differs from the file in commit 24b6ad7 in lines 28, 58, and 63 only
    And in each of those lines the only change is the word "beside" to "under"
    And every other note line in the journal reads as in the journal before this change

  Scenario: The two notes files agree
    Then the first January, July, and August lines under "Months" in "preview/page-notes.md" read as the journal prints them

  # What stays the same

  Scenario: The header of a Monthly Log does not move
    Then on each Monthly Log the title, the global links, the subtitle, and the header rule are in the same place as in the journal before this change
    And each of their links opens the same page as in the journal before this change

  Scenario: Every other page is unchanged
    Then every page except the twelve Monthly Logs has the same text, rules, circles, and links, in the same places, as in the journal before this change
