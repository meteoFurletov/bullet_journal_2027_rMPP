# Monthly calendar design

Drafted by Claude and accepted by Nikita on 2026-12-15. Not yet checked on Paper Pro. See the [monthly calendar intent](intent.md), the [Monthly logs intent](../002-monthly-logs/intent.md), and the [shared journal design](../design.md).

This design changes the body of the twelve Monthly Logs and one word in three notes. It changes no other page. Build moves the texts under [Changes to other documents](#changes-to-other-documents) into their files.

## Layout

The header does not change. The title is the month. The subtitle is **2027 · Weeks**, a link for each week of the month, and a **Future Log** link.

"The cell at column 8" means the cell whose left edge is dot column 8.

| Part | Style | Where |
| --- | --- | --- |
| Weekday initials **M T W T F S S** | Note | Cell row 5. Each is centred in the cell at column 2, 5, 8, 11, 14, 17, or 20 |
| Day columns | | Seven, Monday to Sunday. Each is three cells wide. They start on columns 2, 5, 8, 11, 14, 17, and 20 and fill the content width |
| Week rows | | One for each week of the month. Each is three cells tall. The first is on cell rows 6–8, the second on 9–11, and so on |
| Week rules | Warm grey, 2 points | One above each week and one below the last, from column 2 to column 23. The first is on dot row 6. The rest follow every three rows |
| Day box | | Three cells by three, 189 points or 21 mm each way. It lies in its weekday's column and its week's row |
| Day number | Label | Centred in the top-left cell of its box. It opens its daily page |
| **Goals** | Heading | Cell row 26. It starts on column 2 |
| Goal numbers **1 2 3** | Meta | Cell row 27. Centred in the cells at columns 2, 9, and 16 |
| Goal space | | Three goals side by side on cell rows 27–29. Each is seven cells wide |
| Notes | Note | Cell rows 31 and 32, as today |

- Boxes for days outside the month are empty. They hold no number and no link.
- There are no vertical rules. See [open question 2](#open-questions).
- The eight cells of a box beside and under its number are for writing. An entry goes under the number.
- The weeks in the subtitle are the rows of the calendar, in the same order. No week number is printed in the calendar. See [open question 4](#open-questions).
- Cell row 30 is empty, so one blank row separates the goals from the notes.

### Months of four, five, and six weeks

**Goals** is on cell row 26 in every month. The rows between the calendar and **Goals** are open dot grid. See [open question 1](#open-questions).

| Weeks | Months | Week rows | Rules on dot rows | Open rows above **Goals** |
| ---: | --- | --- | --- | --- |
| 4 | February | Cell rows 6–17 | 6, 9, 12, 15, 18 | 18–25, eight rows |
| 5 | January, March, April, June, July, September, October, November, December | Cell rows 6–20 | 6, 9, 12, 15, 18, 21 | 21–25, five rows |
| 6 | May, August | Cell rows 6–23 | 6, 9, 12, 15, 18, 21, 24 | 24–25, two rows |

Three examples fix the placing. January 1st is a Friday, so its number is in the cell at column 14 on cell row 6. August 1st is a Sunday, alone in its row, in the cell at column 20 on cell row 6. August 31st is a Tuesday in the sixth row, in the cell at column 5 on cell row 21.

### Tap areas

A day number uses the shared rule: its tap area is one cell tall and two cells wide, centred on the number. See [open question 3](#open-questions).

- The area is 126 by 63 points. It runs from half a cell left of its box to one and a half cells inside it, on the top row of the box.
- Two neighbouring areas in a week are one cell apart. Areas in neighbouring weeks are two cells apart. No two tap areas on the calendar touch.
- A Monday's area starts at dot column 1.5, half a cell into the side margin. The day numbers at the left of today's Monthly Log do the same.
- The calendar adds no link and removes none. Each Monthly Log keeps its links: three global links, its weeks, **Future Log**, and its days. January has 40.

### Goals

Each goal has its number cell and six more cells on its first row, then two rows of seven cells. That is 20 cells for writing. Today each goal has 41: two rows of 21 cells, less the number cell. See [open question 5](#open-questions).

## Measurements

Measured with the fonts in `preview/fonts/` and reportlab 5.1.3. I built a mock-up of the whole journal outside the repository and read it back with PyMuPDF. The scripts and the mock-up pages are in the shared notes folder of this group of sessions, under `008-design/`. That folder is outside the repository.

| Text | Width (pt) | Room (pt) |
| --- | ---: | ---: |
| Weekday initial **W**, the widest | 25.90 | 63 |
| Day number **24**, the widest | 40.22 | 63 |
| Goal number **2**, the widest | 18.63 | 63 |
| Heading **Goals** | 113.52 | 441 |
| August subtitle, with six weeks, unchanged | 959.41 | 1,323 |
| January note, new wording | 1,096.99 | 1,204 |
| July note, new wording | 1,001.16 | 1,204 |
| August note, new wording | 1,041.64 | 1,204 |

- A day number's cap height is 23.8 points. It sits 19.6 points below the rule above it.
- A weekday initial's cap height is 18.2 points. Its baseline is 22.4 points above the rule on dot row 6.
- The journal still has 538 pages and 3,550 links. Every link opens the same page as before.
- The journal has 133 warm grey rules, up from 107. The Monthly Logs have 73: one more than the number of weeks on each page.
- The journal has 84 weekday initials on the Monthly Logs, down from 365. So it has 861 strings in the Note style, down from 1,142.
- The Monthly Logs still have 61 pairs of overlapping tap areas, all on the subtitle row. This design does not touch them. They stay in [`balka/todo.md`](../todo.md).
- The mock-up PDF is 1,348,462 bytes. Today's is 1,351,078.

## Notes

Three lines change one word. Each is the first note line of its month. No other line changes, and the two files stay in step.

| Month | Today | New |
| --- | --- | --- |
| January | Log events and deadlines beside their date. Keep it short: future you only needs a hook. | Log events and deadlines under their date. Keep it short: future you only needs a hook. |
| July | Summer pages can be lighter. A word beside the date is still a record of the day. | Summer pages can be lighter. A word under the date is still a record of the day. |
| August | Summer days can have short entries. A word or two beside the date is still a record. | Summer days can have short entries. A word or two under the date is still a record. |

- In `preview/notes.py` these are lines 24, 36, and 38. In `preview/page-notes.md` they are lines 28, 58, and 63.
- Each new line is 9.62 points narrower than the old one. The widest line in the journal is still the October line, at 1,196.21 points.
- All 632 lines are still different from one another.
- `page_month` in `preview/journal_preview.py` holds a fallback line that also says "beside their date". It is never printed, because every month has its own notes. Build changes it to "under their date" so the script does not keep the old instruction.

## Changes to other documents

Build makes these changes word for word.

### `balka/002-monthly-logs/spec.md`

The whole file becomes:

```markdown
# Monthly Log design

Layout accepted on 2026-11-27. The body became a calendar with the [monthly calendar design](../008-monthly-calendar/spec.md). See the [Monthly logs intent](intent.md), the [monthly calendar intent](../008-monthly-calendar/intent.md), and the [shared journal design](../design.md).

## Layout

The title is the full month name, such as **January**. The subtitle shows **2027** and **Weeks**, followed by a link to every week that includes a day of the month and a **Future Log** link.

Monthly Logs use the shared 7 mm grid. The month is a calendar of seven day columns, Monday to Sunday. Each column is three cells wide, so the seven fill the content width from column 2 to column 23. Grey weekday initials sit on cell row 5, each centred in the first cell of its column.

Each week of the month has one row, three cells tall. The first week is on cell rows 6–8. A month has four, five, or six weeks, so the calendar ends on dot row 18, 21, or 24. A rule runs across the content width above each week and below the last. There are no vertical rules.

Each day has a box of three cells by three. Its number is centred in the top-left cell and opens its daily page. The other eight cells are for writing. Boxes for days outside the month are empty. The weeks in the subtitle are the rows of the calendar, in the same order.

**Goals** is on cell row 26 in every month. The three goals sit side by side on cell rows 27–29. Each is seven cells wide and has a grey number in its first cell. The rows between the calendar and **Goals** are open dot grid. Cell row 30 is empty. Two guidelines sit at the bottom of the page.

## Review

Use August to check a month of six weeks and February to check a month of four. Write a week of entries to check the room in a box.
```

### `balka/design.md`

- **First paragraph.** After "that change is not yet checked on Paper Pro." add: "The Monthly Log became a calendar with the [monthly calendar design](008-monthly-calendar/spec.md); that change is not yet checked on Paper Pro either."
- **Section 8.** After "The notes for every page were reviewed and accepted with Nikita on 2026-11-27." add: "Three Monthly Log notes changed "beside" to "under" with the [monthly calendar design](008-monthly-calendar/spec.md)."
- **Section 9.** The **Monthly Log** line becomes:

  ```markdown
  - **Monthly Log.** It is a calendar of seven day columns, Monday to Sunday, each three cells wide. Weekday initials are on cell row 5. Each week has a row three cells tall, starting on cell row 6, with a rule above each week and below the last. A day's number is centred in the top-left cell of its box and opens its daily page. **Goals** is on cell row 26 in every month. The three goals sit side by side on cell rows 27–29, each seven cells wide.
  ```

- **Section 10.** Add "[Monthly calendar](008-monthly-calendar/spec.md)" at the end of the list.
- **Review.** "Write a full week of entries in the Monthly Log to test the eight-cell writing rows." becomes: "Write a full week of entries in a Monthly Log to test the three-cell boxes, and make the checks in [`features/monthly-calendar-on-paper-pro.feature`](../features/monthly-calendar-on-paper-pro.feature)."

Sections 1 to 7 do not change. Section 7 already names "weeks in a Monthly Log" among the groups a rule may separate.

## Existing scenarios

"The old journal" in [`features/atelier-style.feature`](../../features/atelier-style.feature) is the build from commit `2588345`. Its layout and links are those of today's journal.

### Scenarios this change alters

Two scenarios in `features/atelier-style.feature` would fail once the calendar is built. Build replaces each with the text below, word for word, and changes nothing else in that file.

1. **The layout does not move.** It says every text and rule on every page is where it was. On the twelve Monthly Logs the day numbers, the weekday initials, the week rules, **Goals**, and the goal numbers all move. That is the change the intent asks for. The scenario becomes:

   ```gherkin
   Scenario: The layout does not move outside the Monthly Log bodies
     Then on every page except the twelve Monthly Logs, every text is in the same cell row as in the old journal
     And on those pages every text that starts or ends on a dot column does so on the same dot column as in the old journal
     And on those pages every centred number is centred in the same cell as in the old journal
     And on those pages every rule and circle is in the same place as in the old journal
     And on each Monthly Log the title, the global links, the subtitle, the header rule, and the two note lines are in the same place as in the old journal
   ```

2. **The notes keep their words.** It says both notes files are the same as in commit `2588345`. Three lines in each now change one word, as the intent requires. The scenario becomes:

   ```gherkin
   Scenario: The notes keep their words, except three monthly lines
     Then "preview/notes.py" differs from the file in commit 2588345 in three lines only
     And "preview/page-notes.md" differs from the file in commit 2588345 in three lines only
     And those lines are the first note of January, of July, and of August
     And each reads as "features/monthly-calendar.feature" gives it
   ```

### Scenarios that still hold

These scenarios in `features/atelier-style.feature` name a Monthly Log or compare with the old journal. They stay as written. Each held in the mock-up.

| Scenario | Why it still holds |
| --- | --- |
| Each type style has one font, size, and colour | **Goals** on the January Monthly Log is still a Heading |
| The journal has five type styles and no others | Initials are Note, day numbers are Label, goal numbers are Meta |
| The journal keeps its pages and links | 538 pages and 3,550 links. Each day number moves but still opens its day |
| A tap area keeps its size | Day **1** on the January Monthly Log is 126 by 63 points |
| Every note fits its line | The three new lines are narrower. The October line is still the widest |
| A day number fits its cell | **24** is 40.22 points wide |
| The dots are warm grey, The page stays white | The calendar adds only warm grey rules, ink numbers, and grey initials |

The three scenarios in [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature) that open a Monthly Log also stay as written. The January page still has day numbers, **Goals**, and week rules, and the October page still has its two notes. They have not been run.

### What covers the behaviour this change keeps

- **Every other page keeps its layout and its links.** Covered by "The journal keeps its pages and links" and the altered "The layout does not move outside the Monthly Log bodies". The new scenario "Every other page is unchanged" compares with the journal just before this change.
- **Each month still has one page.** Covered by the 538 pages in "The journal keeps its pages and links" and by a new scenario.
- **The page follows the shared design.** Covered by the type, colour, dot, and rule scenarios in `features/atelier-style.feature`.

One gap is not filled. No scenario says what the Monthly Log subtitle shows or what its links open. Only the comparison with the old journal covers it. The page designs 001 to 006 have no scenarios of their own, as the [Atelier style design](../007-atelier-style/spec.md#acceptance-scenarios) recorded.

## Check on Paper Pro

Nothing has been checked on the device. The mock-up shows that the calendar fits the grid. It cannot show that 21 mm is enough to write in or that the numbers are easy to tap. Nikita makes these checks with the whole built journal. They are in [`features/monthly-calendar-on-paper-pro.feature`](../../features/monthly-calendar-on-paper-pro.feature).

1. **Shape of the month.** The weeks and weekends show without counting days.
2. **Room in a box.** A short entry fits under its number.
3. **Days without vertical rules.** It is clear which day an entry belongs to.
4. **Tapping.** A day number opens its own daily page at the first tap.
5. **Writing.** Writing in a box does not open a daily page.
6. **Goals.** A goal fits its space, and the goals are in view while writing in the calendar.

If a check fails, the finding returns to Design.

## Acceptance scenarios

- [`features/monthly-calendar.feature`](../../features/monthly-calendar.feature) covers the built PDF and the notes files.
- [`features/monthly-calendar-on-paper-pro.feature`](../../features/monthly-calendar-on-paper-pro.feature) covers the device.

The repository has no scenario runner. The scenarios are a manual checklist. They have not been run.

In the new scenarios, "the journal before this change" is the build from commit `24b6ad7`, where the intent was accepted.

## Delivery and maintenance

This change does not affect how the journal is built or loaded. The command and the output file are the same. The PDF stays about 1.35 MB.

## Open questions

None. The draft raised five questions and followed its recommendation for each. Nikita accepted the design as drafted, which settles them as recommended. Checks 3 and 6 on the device can still reopen questions 2 and 5.

1. **Does Goals stay on cell row 26, or follow the calendar?** I recommend row 26 in every month. The goals are then in one place all year, next to the notes that speak of them, as in the January and August pages Nikita saw. The cost is an open band above them: five rows in nine months and eight in February. The other choice puts **Goals** one row below the calendar and moves the band under the goals, where it looks like part of them.
2. **Are vertical rules needed between days?** I recommend none. The shared design uses a rule only to separate groups, and a week is the group here. Each number marks where its box starts, and the dot grid marks the rest. A trip of several days can run across its boxes. The pages Nikita chose had none. The other choice adds six rules on columns 5 to 20, which gives the look of a printed calendar and more lines on e-ink. Check 3 on the device decides it.
3. **Is a tap area two cells wide right in a three-cell box?** I recommend yes, centred on the number, as the shared rule says. A finger misses to either side equally, so the area reaches half a cell into the box on the left. Nothing else there can be tapped, and neighbours stay a cell apart. The other choice is the whole top row of the box, three cells. That is a bigger target, but neighbours would touch, and a hand resting on the writing space would open days.
4. **Do the week links stay only in the subtitle?** I recommend yes. The seven columns use the whole content width, so a week number has no cell of its own. The subtitle lists the weeks in row order. The other choice puts a small week number inside each Monday box, which takes writing room and adds 61 links.
5. **Is the smaller goal space enough?** Each goal has 20 writing cells, down from 41. I recommend keeping it: a goal is a short phrase, and the pages Nikita chose had this. The other choice moves **Goals** up to cell row 25 and gives each goal four rows. Check 6 on the device decides it.
