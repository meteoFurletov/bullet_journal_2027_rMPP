# Monthly calendar build plan

Accepted by Nikita on 2026-12-15. See the [intent](intent.md), the [design](spec.md), and the scenarios in [`features/monthly-calendar.feature`](../../features/monthly-calendar.feature).

## What the work proves

Every scenario in `features/monthly-calendar.feature`, and every scenario in [`features/atelier-style.feature`](../../features/atelier-style.feature) after the two replacements the design gives. The repository has no scenario runner, so Build checks each one with a throwaway script and records the result under [Checks](#checks).

The scenarios in [`features/monthly-calendar-on-paper-pro.feature`](../../features/monthly-calendar-on-paper-pro.feature) are Nikita's to run on the device. Build does not claim them.

## Files to change

| File | Change |
| --- | --- |
| `preview/journal_preview.py` | `page_month` draws the calendar and the goals as the design's layout table says. Its fallback note says "under their date". Nothing else in the script changes. |
| `preview/notes.py` | Lines 24, 36, and 38: "beside" becomes "under". |
| `preview/page-notes.md` | Lines 28, 58, and 63: the same. |
| `balka/002-monthly-logs/spec.md` | Replaced with the design's text, word for word. |
| `balka/design.md` | The five changes the design lists: first paragraph, sections 8, 9, and 10, and Review. |
| `features/atelier-style.feature` | The two scenarios the design replaces, word for word. Nothing else in the file. |

## Order of work

1. Change `page_month` and the notes.
2. Build the journal from the working tree, from commit `24b6ad7`, and from commit `2588345`.
3. Go through the scenarios of both feature files.
4. Change the documents and the two scenarios.
5. Record the results below.

## Risks and rollback

- **A scenario and the layout table disagree.** The design is the contract. Build stops and returns the finding to Design; it does not pick one.
- **Another page moves.** `page_month` is the only function that changes, so this would be a mistake in Build. The comparison with `24b6ad7` on all 526 other pages catches it.
- **Rollback.** The change is one commit. Reverting it restores the two lists of days and the old wording.

## Alternatives considered

- **Draw the calendar from Python's `calendar` module.** The script already has `week_start` and the list of weeks for the subtitle. Using the same weeks keeps the rows and the subtitle links in step by construction.
- **Move Goals into a shared helper for other pages.** No other page has goals. It stays inside `page_month`.

## Checks

Checked on 2026-12-15 against the working tree on top of commit `a1469af`, with reportlab 5.1.3.

The repository has no scenario runner, so no Gherkin ran. Each scenario was checked with a throwaway script that is not in the repository. The script recorded every string, rule, circle, and link that three builds draw: this one, the build from `24b6ad7`, and the build from `2588345`. It also read this build's PDF with PyMuPDF.

`features/monthly-calendar.feature`:

| Scenarios | Result |
| --- | --- |
| Each month has one Monthly Log | Pass. Pages 7 to 18, January to December. |
| Weekday initials head the seven day columns | Pass on all twelve months. |
| A month has one row of boxes for each week | Pass. All twelve rows of the scenario's table. |
| A day's number is in the top-left cell of its box | Pass. The thirteen examples, and all 365 days against the calendar. |
| Every day of the month is on the calendar once | Pass on all twelve months. |
| Boxes for days outside the month are empty | Pass on August. |
| A rule runs above each week and below the last | Pass on all twelve months. 73 rules, as the design says. |
| A day's box leaves eight cells for writing | Pass for January 13th. |
| The weeks in the subtitle are the rows of the calendar | Pass on August. |
| A day's number opens its daily page | Pass. The five examples in the PDF, and every day link against its date. |
| A day's tap area is two cells wide and centred on its number | Pass for January 13th. |
| No two tap areas on the calendar touch | Pass. 63 points apart in a week and 126 between weeks, on all twelve months. |
| Only the day numbers can be tapped below the header | Pass. January has 40 links. |
| Goals is in the same place in every month; the three goals sit side by side; three open rows and a blank row | Pass on all twelve months. |
| Three notes say to write under the date | Pass. |
| No other note changes; the two notes files agree | Pass. Both files differ from `24b6ad7` in the three named lines only, and only in that word. All 632 note lines are still different from one another. |
| The header of a Monthly Log does not move | Pass on all twelve months. |
| Every other page is unchanged | Pass. The other 526 pages draw the same text, rules, circles, and links in the same places as the build from `24b6ad7`. |

`features/atelier-style.feature`, with the two scenarios the design replaced. All 23 scenarios are listed. The first fourteen were checked with the build. The last nine were checked on 2026-12-15 against commit `ba13f53`, after [Test](test.md) found that they had no recorded result.

| Scenario | Result |
| --- | --- |
| The journal embeds only the Atelier fonts | Pass. |
| Each type style has one font, size, and colour | Pass. **Goals** on the January Monthly Log is still a Heading. |
| The journal has five type styles and no others | Pass on all 538 pages. |
| The link for the current section is information | Pass. No header changed from the build from `24b6ad7`. |
| The header rule is the one accent | Pass. One terracotta rule on each Monthly Log, and the other pages are unchanged. |
| Every other rule is warm grey | Pass. All 133 other rules are warm grey and 2 points wide. |
| The scale circles take the new ink | Pass. The daily pages are unchanged from the build from `24b6ad7`. |
| The page stays white | Pass. Only the four colours appear on all 538 pages. |
| The journal keeps its pages and links | Pass. 538 pages and 3,550 links, each opening the same page as in the build from `2588345`. |
| The layout does not move outside the Monthly Log bodies | Pass. |
| A tap area keeps its size | Pass. Day **1** on the January Monthly Log is 126 by 63 points. |
| The notes keep their words, except three monthly lines | Pass. |
| Every note fits its line | Pass. The October line is still the widest at 1,196 points. The build prints no warning. |
| A day number fits its cell | Pass. **24** is 40 points wide. |
| A title is centred by the cap height of Caslon Display | Pass. 29.88 points above and below. |
| Other text is centred by the cap height of Lexend | Pass. 17.50 points above and below. |
| Global links sit on the title baseline | Pass. |
| The dots are warm grey | Pass. 910 dots on each of the 538 pages. |
| The longest title clears the global links | Pass. The gap is 86.55 points. |
| The longest week range stays in its column | Pass. It ends 128.44 points before the next column. |
| The longest daily subtitle clears the scales | Pass. It ends 154.06 points before the first circle. |
| The fonts folder holds the Atelier fonts and their licences | Pass. |
| A missing font stops the build | Pass. Checked in a copy outside the repository. |

Two counts match the design: 133 warm grey rules and 861 strings in the Note style. The journal draws 6,642 strings in all, down from 6,923, because the Monthly Logs have 84 weekday initials where they had 365. The design gives no total. The PDF is 1,348,464 bytes; the design's mock-up was 1,348,462.

Not checked: anything on Paper Pro. The scenarios in `features/monthly-calendar-on-paper-pro.feature` are open.

## Departures from the plan

- **Nine Atelier scenarios were checked late.** The plan says Build checks every scenario of both feature files. With the build, nine scenarios in `features/atelier-style.feature` were left out, on the grounds that `page_month` is the only function that changed. Test found the gap, and the nine were then checked against commit `ba13f53`. All hold.
- **A count was credited to the design.** The first record said the total of 6,642 strings matched the design. The design gives no total. The Checks section now says so.

The documents and the two scenarios were changed with the design's text, word for word.
