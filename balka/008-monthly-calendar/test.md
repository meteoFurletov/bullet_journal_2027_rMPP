# Monthly calendar test

Verified by Claude in a fresh session on 2026-12-15. The stage owner is Nikita. See the [intent](intent.md), the [design](spec.md), the [build plan](plan.md), and the scenarios in [`features/monthly-calendar.feature`](../../features/monthly-calendar.feature) and [`features/atelier-style.feature`](../../features/atelier-style.feature).

## Result

The built journal does what the design says. Every scenario in `features/monthly-calendar.feature` holds. Every scenario in `features/atelier-style.feature` holds as it now reads.

Two findings are open. Both are about what `plan.md` records. Neither changes the PDF, the scenarios, or the designs. See [Findings](#findings).

Added by Build on 2026-12-15: both findings were corrected in `plan.md` in commit `8f12d93`. The verifier was stopped before it checked that correction, so it has not been verified independently. Nikita said the result is good enough, and the test is recorded as it stands.

The scenarios were reviewed by hand. The repository has no scenario runner, so no Gherkin ran.

Nothing was checked on Paper Pro. The eight scenarios in [`features/monthly-calendar-on-paper-pro.feature`](../../features/monthly-calendar-on-paper-pro.feature) are open. They are Nikita's. The scenarios in [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature) are open too.

## What was checked

- **Revision.** Commit `ba13f53` on `main`, which is also `origin/main`. The working tree was clean.
- **The journal before this change.** The build from commit `24b6ad7`.
- **The old journal.** The build from commit `2588345`.
- **Builds.** Each commit was exported with `git archive` to a folder outside the repository and built there with `python preview/journal_preview.py <output.pdf>`. Nothing was written into the repository except this file.
- **Tools.** Python 3.13.13, reportlab 5.1.3, PyMuPDF 2.2, fontTools 4.69.1, and poppler 24.02.0, in a virtual environment outside the repository.
- **Checks.** I wrote my own scripts. I did not read or use Build's. The scripts read the three PDFs with PyMuPDF: every string, rule, circle, dot, link, and colour operator on all 538 pages. Widths and cap heights were read again from the font files with fontTools. The expected calendar came from Python's `calendar` module, not from the build script.
- **Evidence.** The scripts and their output are in `/tmp/claude-1000/-home-meteof-Projects-bullet-journal-2027-rMPP/2e90b931-6d9b-4fd3-905b-0d0a9f69957f/scratchpad/008-test/`. `out/docs_check.txt`, `out/calendar.txt`, and `out/atelier.txt` hold the output. That folder is outside the repository and does not survive a reboot.

The three builds are 1,348,464 bytes (`ba13f53`), 1,351,078 bytes (`24b6ad7`), and 1,319,592 bytes (`2588345`). A second build of `ba13f53` gave the same pages and links.

## Scenarios in `features/monthly-calendar.feature`

Each row was checked by hand with the scripts above. "All twelve" means the check also ran on every Monthly Log, not only the months the scenario names.

| Scenario | Result | Observed |
| --- | --- | --- |
| Each month has one Monthly Log | Pass | Pages 7 to 18 are titled **January** to **December** in order. No other page has a month name as its title. |
| Weekday initials head the seven day columns | Pass | **M T W T F S S** on cell row 5, centred in the cells at columns 2, 5, 8, 11, 14, 17, and 20. Lexend Regular 26 in `#6F665A`. The page has nine Note strings: the seven initials and two note lines. All twelve: the same. |
| A month has one row of boxes for each week | Pass | All twelve rows of the table. February has rows 6 to 15, May and August 6 to 21, the rest 6 to 18. |
| A day's number is in the top-left cell of its box | Pass | The thirteen examples. Also all 365 days: each number is centred in the cell that Python's calendar gives. Lexend Medium 34 in `#2B2620`. |
| Every day of the month is on the calendar once | Pass | All twelve: each number from 1 to the last day once, and no other. |
| Boxes for days outside the month are empty | Pass | August's first row holds only **1**, in the Sunday column. Its last row holds only **30** and **31**. The other eleven boxes hold no text and no link of their own. All twelve: the 62 boxes outside a month are the same. See note 1. |
| A rule runs above each week and below the last | Pass | The three examples, and all twelve. Each rule is `#9C9488`, 2 points, from column 2 to column 23. The only other rule on each page is the header rule. 73 rules in all. |
| A day's box leaves eight cells for writing | Pass | **13** is in the cell at column 8 on cell row 12. Rules run on dot rows 12 and 15. The other eight cells hold only dots. See note 2. |
| The weeks in the subtitle are the rows of the calendar | Pass | August reads "2027 · Weeks 30 31 32 33 34 35 · Future Log". **30** opens Week 30 Action Plan and **35** opens Week 35 Action Plan. All twelve: each week link opens the plan whose date range holds that row's days. No week number is printed in a calendar. |
| A day's number opens its daily page | Pass | The five examples. Also all 365: each number opens the page with that date as its title and that weekday in its subtitle. |
| A day's tap area is two cells wide and centred on its number | Pass | 126 by 63 points, from dot column 7.5 to 9.5 and dot row 12 to 13. |
| No two tap areas on the calendar touch | Pass | All twelve: 63 points between neighbours in a week and 126 between weeks. No day area overlaps or touches any other tap area. All 365 are 126 by 63. |
| Only the day numbers can be tapped below the header | Pass | January has 40 links: 3 global, 5 weeks, **Future Log**, and 31 days. No tap area covers an initial, **Goals**, or a goal number. All twelve have the same number of links as before. |
| Goals is in the same place in every month | Pass | All twelve: **Goals** starts on dot column 2 in cell row 26, Lexend SemiBold 40 in `#2B2620`. The rows between the calendar and **Goals** hold only dots: 18 to 25 in February, 24 to 25 in May and August, 21 to 25 in the rest. |
| The three goals sit side by side | Pass | All twelve: **1**, **2**, **3** on cell row 27, centred in the cells at columns 2, 9, and 16. Lexend Regular 34 in `#6F665A`. |
| The goals have three open rows and a blank row beneath | Pass | All twelve: rows 27 to 29 hold the three numbers and dots. Row 30 holds dots. The note lines are on cell rows 31 and 32. |
| Three notes say to write under the date | Pass | The January, July, and August pages print the three lines as the scenario gives them. |
| No other note changes | Pass | `preview/notes.py` differs from `24b6ad7` in lines 24, 36, and 38 only. `preview/page-notes.md` differs in lines 28, 58, and 63 only. In each line the only change is "beside" to "under". The printed notes differ from the journal before on pages 7, 13, and 14 only. |
| The two notes files agree | Pass | The three lines under "Months" read as the journal prints them. All 632 bullets in `page-notes.md` are the 632 printed note lines, in the same order. All 632 are different. |
| The header of a Monthly Log does not move | Pass | All twelve: the title, global links, subtitle, and header rule are at the same points as before. Each header link opens the same page. |
| Every other page is unchanged | Pass | The other 526 pages have the same text, rules, circles, dots, and links in the same places. Their content streams are the same bytes in both builds. |

## Scenarios in `features/atelier-style.feature`

"All pages" means the check also ran on every page.

| Scenario | Result | Observed |
| --- | --- | --- |
| The journal embeds only the Atelier fonts | Pass | `pdffonts` lists the four fonts, all embedded. The file names no Newsreader and no Helvetica. |
| Each type style has one font, size, and colour | Pass | All seven examples. The Days page has 42 weekday initials and 30 week numbers in Lexend Regular 26 `#6F665A`. |
| The journal has five type styles and no others | Pass | 6,642 strings: 538 Title, 88 Heading, 3,489 Label, 1,666 Meta, 861 Note. Before: 6,923, with 1,142 Note. |
| The link for the current section is information | Pass | **Index** on Months & Weeks is grey Regular and has no tap area. **Days** and **Projects** are ink Medium. |
| A title is centred by the cap height of Caslon Display | Pass | 29.88 points above and below. |
| Other text is centred by the cap height of Lexend | Pass | 17.50 points above and below for **Months**. All pages: every string outside the title band is centred in its cell row by its own font's cap height. |
| Global links sit on the title baseline | Pass | All four baselines are 168.12 points from the top. All pages: the same. |
| The header rule is the one accent | Pass | Project 1 board: `#CC5E3C`, 3 points, dot row 4, column 2 to 23. All pages: one such rule and nothing else terracotta. |
| Every other rule is warm grey | Pass | The rule under the headings and the three vertical rules are `#9C9488` and 2 points. All pages: 671 rules, 538 terracotta and 133 warm grey, all between dots. |
| The dots are warm grey | Pass | Every page: 910 dots, 26 by 35, 63 points apart, `#9C9488`, 2.2 points in radius. |
| The scale circles take the new ink | Pass | Eight circles on January 1st, `#2B2620` outline, 2.5 points, no fill. All pages: 2,920 circles, the same. |
| The page stays white | Pass | Every page sets only the four colours. No page has a rectangle, an image, a shading, or a filled path other than the dots. |
| The journal keeps its pages and links | Pass | 538 pages with the same titles in the same order as the old journal. 3,550 links. Each covers the same words and opens the same page as in the old journal. |
| The layout does not move outside the Monthly Log bodies | Pass | On the 526 other pages every string is in the same cell row. 1,806 strings start on the same dot column, 526 end on the same one, and 438 numbers are centred in the same cell. Every rule and circle is in the same place. On each Monthly Log the title, global links, subtitle, header rule, and two note lines are where they were. See note 3. |
| A tap area keeps its size | Pass | Day **1** on the January log: 126 by 63 points. All pages: every tap area is 63 or 126 points tall, lies on dot rows, and is at least 126 points wide. |
| The notes keep their words, except three monthly lines | Pass | Both files differ from `2588345` in three lines only. They are the first note of January, July, and August. Each reads as `features/monthly-calendar.feature` gives it. |
| Every note fits its line | Pass | The build prints nothing. 632 lines. The widest is the October line at 1,196.21 points. The next is 1,183.68. |
| The longest title clears the global links | Pass | 86.55 points, 1.37 cells. No page has less. |
| The longest week range stays in its column | Pass | **May 31 – Jun 6** is 249.56 points wide and ends 128.44 points before the next column. |
| The longest daily subtitle clears the scales | Pass | 612.65 points wide. It ends 152.81 points before the first circle. |
| A day number fits its cell | Pass | **24** is 40.22 points wide. It is the widest day number. Every initial, day number, and goal number on the Monthly Logs lies inside its cell. |
| The fonts folder holds the Atelier fonts and their licences | Pass | The folder holds exactly the seven files. It is unchanged since commit `679ea6b`. |
| A missing font stops the build | Pass | Checked in a copy outside the repository. The build prints "Missing from preview/fonts/: Lexend-Medium.ttf. No journal was written.", exits with status 1, and writes no file. |

Other checks, beyond the scenarios:

- Every string's drawn width equals its width from the font file.
- `--notes-sample` still builds 14 pages with the same four fonts.
- I rendered the February, January, and August Monthly Logs with `pdftoppm` and looked at them. Each shows seven columns under the initials, one row of boxes per week, a rule above each week and below the last, **Goals** and three numbers side by side on the same rows, and two notes. February has four rows, January five, and August six. Nothing overlaps or is cut off. August's first row holds only **1** at the right. Its last row holds only **30** and **31** at the left.

## Documents

- **Scenarios and design.** `features/monthly-calendar.feature`, `features/monthly-calendar-on-paper-pro.feature`, `spec.md`, and `intent.md` have the same Git blob IDs as in the design commit `f52e998`. No check was weakened, skipped, or removed.
- **`features/atelier-style.feature`.** I applied the design's two scenarios to the file from `f52e998`. The result is the file in `ba13f53`, byte for byte. It still has 23 scenarios.
- **`balka/002-monthly-logs/spec.md`.** It is the design's block, byte for byte.
- **`balka/design.md`.** I applied the design's five changes to the file from `a1469af`. The result is the file in `ba13f53`, byte for byte. Sections 1 to 7 did not change.
- **`preview/journal_preview.py`.** Only `page_month` changed. Its fallback note says "under their date". The word "beside" is gone from the script.
- **The build commit.** It changes the six files the plan lists and `plan.md`. Nothing else.
- **The design's measurements.** All match to the second decimal: 25.90, 40.22, 18.63, 113.52, 959.41, 1,096.99, 1,001.16, 1,041.64, and 9.62 points. So do the counts: 133 warm grey rules up from 107, 73 on the Monthly Logs, 84 initials down from 365, 861 Note strings down from 1,142, and 61 overlapping pairs on the subtitle rows.

## Claims in `plan.md`

Every row of the two tables under Checks is true. So are these: 73 rules, 40 links in January, 632 different note lines, 526 unchanged pages, 538 pages and 3,550 links, the October line at 1,196 points, and a PDF of 1,348,464 bytes against the mock-up's 1,348,462.

The plan says `page_month` is the only function that changed. That is true.

Two things in the plan do not hold. They are the findings below.

## Findings

Both are documentation findings, so they return to Build.

1. **`plan.md` says a count matches the design, and the design does not state it.** The sentence is "The counts match the design: 133 warm grey rules, 861 strings in the Note style, and 6,642 strings in all."
   - The design states 133 and 861. Both are right.
   - The design states no count of all strings. "6,642" appears nowhere in `spec.md` or in either feature file.
   - The count itself is right. The build has 6,642 strings. The journal before had 6,923, and the Monthly Logs lost 281 weekday initials.
   - Evidence: `grep -n "6,642" balka/008-monthly-calendar/spec.md` finds nothing. `out/atelier.txt` has the counts.
2. **`plan.md` says Build checks each scenario and records the result. Checks does not, and the departures say "None".**
   - "What the work proves" names every scenario in both feature files. It says Build "checks each one with a throwaway script and records the result under Checks".
   - Checks says four Atelier scenarios were not rechecked: the two about cap heights, the dots, and a missing font.
   - Checks records no result for three more: "The longest title clears the global links", "The longest week range stays in its column", and "The longest daily subtitle clears the scales".
   - Its row "Fonts, five type styles, four colours" does not say which scenarios it covers. It may or may not cover "Global links sit on the title baseline" and "The fonts folder holds the Atelier fonts and their licences".
   - "Departures from the plan" says "None".
   - The PDF is not affected. I checked all 23 Atelier scenarios, and all hold.

## Notes

These are not findings. They may help on the device or in a later design.

1. **A neighbour's tap area reaches into an empty box.** The scenario says the empty boxes hold no link. I read that as no link of their own, as the design's "They hold no number and no link" does. No tap area is centred in an empty box. But the tap area of August **1** runs from dot column 19.5 to 21.5, so it covers half a cell of the empty Saturday box. The design's tap rule says an area starts half a cell left of its box.
2. **Tap areas cover part of the writing cells.** The eight cells of a box hold only dots. But a day's own tap area covers half of the cell right of its number, and the next day's area covers half of the top-right cell. In the box of January 13th these are the right half of the top-right cell and the left half of the top-middle cell. Check 5 on the device, "Writing in a box does not open a daily page", covers this.
3. **Seven flowing strings.** In the old journal **Future Log** ended exactly on dot column 17 on seven Monthly Logs. That was chance: it follows the week numbers and is not aligned to the grid. It moved with the Atelier widths in the earlier change. The [Atelier style test](../007-atelier-style/test.md) noted the same strings. In this change it did not move: each is at the same point as in the build from `24b6ad7`. I read "in the same place as in the old journal" for the Monthly Log header as the steps above it read: the same cell row, and the same dot column for text the design aligns to one.
4. **Rule weight in a small render.** At 60 dots per inch some week rules look lighter than others. All are 2 points wide in the PDF. It is the renderer rounding to pixels.

## Outside this change

- 417 pairs of neighbouring tap areas overlap in the whole journal, 61 of them on the Monthly Log subtitle rows. The journal before had the same 417 and 61. This is already in [`balka/todo.md`](../todo.md), and its text is still right.

## Not checked

- Anything on Paper Pro: whether 21 mm is enough to write in, whether the numbers are easy to tap, whether writing opens a page, and whether a goal fits.
- The order in which Build worked, and which scripts and reportlab version Build used. Build's PDF size matches mine with reportlab 5.1.3.
