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

`features/atelier-style.feature`, with the two scenarios the design replaced:

| Scenarios | Result |
| --- | --- |
| Fonts, five type styles, four colours | Pass on all 538 pages. |
| The journal keeps its pages and links | Pass. 538 pages and 3,550 links, each opening the same page as in the build from `2588345`. |
| The layout does not move outside the Monthly Log bodies | Pass. |
| A tap area keeps its size | Pass. |
| The notes keep their words, except three monthly lines | Pass. |
| Every note fits its line; a day number fits its cell | Pass. The October line is still the widest at 1,196 points. |

The counts match the design: 133 warm grey rules, 861 strings in the Note style, and 6,642 strings in all. The PDF is 1,348,464 bytes; the design's mock-up was 1,348,462.

Not rechecked here: the Atelier scenarios about cap heights, the dots, and a missing font. `page_month` is the only function that changed, and none of them depends on it.

Not checked: anything on Paper Pro. The scenarios in `features/monthly-calendar-on-paper-pro.feature` are open.

## Departures from the plan

None. The documents and the two scenarios were changed with the design's text, word for word.
