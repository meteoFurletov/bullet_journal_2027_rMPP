# Manual checklist for balka/007-atelier-style/spec.md.
# The repository has no scenario runner. These scenarios have not been run.

Feature: The journal PDF looks like Atelier
  Every page uses Libre Caslon Display, Lexend, warm ink, and one terracotta rule.
  The layout, the links, and the words of the notes stay as they were.

  Background:
    Given the journal is built with "python3 preview/journal_preview.py bujo-2027.pdf"
    And "the old journal" is the same build from commit 2588345

  # Type

  Scenario: The journal embeds only the Atelier fonts
    Then the journal embeds Libre Caslon Display Regular, Lexend Regular, Lexend Medium, and Lexend SemiBold
    And it embeds no other font
    And Newsreader appears nowhere in the journal

  Scenario Outline: Each type style has one font, size, and colour
    When I open the page "<page>"
    Then the text "<text>" is set in <font> at <size> points in <colour>

    Examples:
      | page                 | text                      | font                         | size | colour  |
      | January 1st          | January 1st               | Libre Caslon Display Regular | 96   | #2B2620 |
      | January Monthly Log  | Goals                     | Lexend SemiBold              | 40   | #2B2620 |
      | January 1st          | Week 53                   | Lexend Medium                | 34   | #2B2620 |
      | January 1st          | Friday                    | Lexend Regular               | 34   | #6F665A |
      | January 1st          | the page note             | Lexend Regular               | 26   | #6F665A |
      | Days, January – June | the weekday initials      | Lexend Regular               | 26   | #6F665A |
      | Days, January – June | the calendar week numbers | Lexend Regular               | 26   | #6F665A |

  Scenario: The journal has five type styles and no others
    Then every piece of text in the journal matches one row of the type table in the spec

  Scenario: The link for the current section is information
    When I open the page "Months & Weeks"
    Then the header text "Index" is set in Lexend Regular at 34 points in #6F665A
    And the header texts "Days" and "Projects" are set in Lexend Medium at 34 points in #2B2620

  Scenario: A title is centred by the cap height of Caslon Display
    When I open the page "Months & Weeks"
    Then the top of the capital M in the title "Months & Weeks" is as far below dot row 1 as its baseline is above dot row 3

  Scenario: Other text is centred by the cap height of Lexend
    When I open the page "Months & Weeks"
    Then the top of the capital M in the heading "Months" is as far below dot row 5 as its baseline is above dot row 6

  Scenario: Global links sit on the title baseline
    When I open the page "January 1st"
    Then the header texts "Index", "Days", and "Projects" share the baseline of the title "January 1st"

  # Colour, dots and rules

  Scenario: The header rule is the one accent
    When I open the page "Project 1" board
    Then the rule on dot row 4 is #CC5E3C and 3 points wide
    And it runs from dot column 2 to dot column 23
    And nothing else on the page is #CC5E3C

  Scenario: Every other rule is warm grey
    When I open the page "Project 1" board
    Then the rule under the column headings is #9C9488 and 2 points wide
    And the three vertical rules are #9C9488 and 2 points wide

  Scenario: The dots are warm grey
    When I open any page
    Then every dot is #9C9488 and 2.2 points in radius
    And the page has 26 dot columns and 35 dot rows, 63 points apart

  Scenario: The scale circles take the new ink
    When I open the page "January 1st"
    Then each of the eight circles has a #2B2620 outline, 2.5 points wide

  Scenario: The page stays white
    When I open any page
    Then the page has no background fill
    And the only colours on it are #2B2620, #6F665A, #9C9488, and #CC5E3C

  # What stays the same

  Scenario: The journal keeps its pages and links
    Then the journal has 538 pages, in the same order as the old journal
    And the journal has 3,550 links
    And every link opens the same page as the same link in the old journal

  Scenario: The layout does not move outside the Monthly Log bodies
    Then on every page except the twelve Monthly Logs, every text is in the same cell row as in the old journal
    And on those pages every text that starts or ends on a dot column does so on the same dot column as in the old journal
    And on those pages every centred number is centred in the same cell as in the old journal
    And on those pages every rule and circle is in the same place as in the old journal
    And on each Monthly Log the title, the global links, the subtitle, the header rule, and the two note lines are in the same place as in the old journal

  Scenario: A tap area keeps its size
    When I open the page "January Monthly Log"
    Then the tap area of the day number "1" is 63 points tall and at least 126 points wide

  Scenario: The notes keep their words, except three monthly lines
    Then "preview/notes.py" differs from the file in commit 2588345 in three lines only
    And "preview/page-notes.md" differs from the file in commit 2588345 in three lines only
    And those lines are the first note of January, of July, and of August
    And each reads as "features/monthly-calendar.feature" gives it

  # Fit

  Scenario: Every note fits its line
    Then the build prints no warning about notes wider than the content area
    And no note line is wider than 1,204 points
    And the widest line is "Keep goals gentle. If October gets heavy, one finished goal is a good month. You're doing fine."

  Scenario: The longest title clears the global links
    When I open the page "Week 30 Action Plan"
    Then at least one cell is empty between the title and the header text "Index"

  Scenario: The longest week range stays in its column
    When I open the page "Months & Weeks"
    Then the week range "May 31 – Jun 6" ends before the week number of the next column

  Scenario: The longest daily subtitle clears the scales
    When I open the page "September 22nd"
    Then the subtitle "Wednesday · Week 38 · September" ends before the first scale circle

  Scenario: A day number fits its cell
    When I open the page "January Monthly Log"
    Then the day number "24" is narrower than one cell

  # Fonts in the repository

  Scenario: The fonts folder holds the Atelier fonts and their licences
    Then "preview/fonts/" holds exactly these files:
      | LibreCaslonDisplay-Regular.ttf |
      | Lexend-Regular.ttf             |
      | Lexend-Medium.ttf              |
      | Lexend-SemiBold.ttf            |
      | OFL-LibreCaslonDisplay.txt     |
      | OFL-Lexend.txt                 |
      | README.md                      |
    And "preview/fonts/README.md" names the source of each font file

  Scenario: A missing font stops the build
    Given "preview/fonts/Lexend-Medium.ttf" is moved away
    When I build the journal
    Then the build stops with a message that names "Lexend-Medium.ttf"
    And no journal is written
