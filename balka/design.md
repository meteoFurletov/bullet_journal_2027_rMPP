# Journal design

Accepted on 2026-11-27. Type and colour changed to [Atelier](007-atelier-style/spec.md) on 2026-12-14. Nikita looked at that change on Paper Pro on 2026-12-15 and reported no failure. The Monthly Log became a calendar with the [monthly calendar design](008-monthly-calendar/spec.md). Nikita looked at that change on Paper Pro on 2026-12-15 as well and reported no failure. These rules apply to every page. A page design may add parts, but it may not change a rule. If a page needs a change, change the rule here and check every page again.

## 1. Canvas and grid

- The canvas is 1620 × 2160 PDF points, as in 2026.
- Every page has the same dot grid with 63-point spacing, about 7 mm on Paper Pro. Monthly Logs use it too.
- The grid is centred on the canvas. The first dot sits 22.5 points from the left edge and 9 points from the top edge. This gives 26 dot columns (0–25) and 35 dot rows (0–34), with equal margins on both sides.
- Dots are 2.2 points in radius and warm grey.
- The space between four dots is a **cell**. Cells are the unit for all layout.

## 2. Page zones

| Zone | Where | Purpose |
| --- | --- | --- |
| Side margins | Columns 0–2 and 23–25 | 148 points of clearance for the toolbar, on either side |
| Content | Columns 2 to 23, 21 cells wide | Everything except the dot grid |
| Top margin | Cell row 0 | Empty |
| Header | Cell rows 1–3, with a rule on dot row 4 | Title, global links, subtitle |
| Body | Cell rows 5–30 | Writing space and page content |
| Guidelines | Cell rows 31–32 | Up to two lines of guidance |
| Bottom margin | Cell row 33 | Empty |

The body starts at cell row 5 on every page. Cell row 4 stays empty, so the header always has one blank row beneath it.

## 3. Header

Every page uses the same header.

- **Title.** Left-aligned on column 2 and centred in cell rows 1–2.
- **Global links.** **Index**, **Days**, and **Projects**, right-aligned to column 23 and placed on the title baseline. One cell separates each link. They appear in this order on every page. The link for the current section uses Meta and cannot be tapped.
- **Subtitle.** On cell row 3. It gives context and links within the journal. Separate its parts with a grey middle dot.
- **Header rule.** On dot row 4 from column 2 to column 23.

| Page | Title | Subtitle |
| --- | --- | --- |
| Months & Weeks index | Months & Weeks | 2027 · **Future Log** |
| Days index | Days | January – June · **July – December** |
| Monthly Log | January | 2027 · Weeks **53 1 2 3 4** · **Future Log** |
| Future Log | Future Log | The current part is grey, and the other parts are links: January – June · **July – December** · **2028 and later** |
| Weekly plan | Week 53 Action Plan | Dec 28 – Jan 3 · **January** · **Reflection** |
| Weekly reflection | Week 53 Reflection | Dec 28 – Jan 3 · **January** · **Action Plan** |
| Daily page | January 1st | Friday · **Week 53** · **January**, with scales at the right |
| Projects index | Projects | 12 boards |
| Project board | Project 1 | Board · **Notes** |
| Project notes | Project 1 | Notes 1 of 3 · **Board** |

Bold marks a link.

## 4. Type

Use Libre Caslon Display for titles and Lexend for everything else, as [Atelier](https://github.com/meteoFurletov/meteofurletov-website/blob/main/src/styles/atelier/GUIDELINES.md) does. The font files are in `preview/fonts/` under the Open Font License, and [its README](../preview/fonts/README.md) names their sources. There are five styles and no others.

| Style | Font | Size (pt) | Colour | Used for |
| --- | --- | ---: | --- | --- |
| Title | Libre Caslon Display Regular | 96 | Ink | One per page |
| Heading | Lexend SemiBold | 40 | Ink | Sections: Months, Weeks, Goals, calendar months, and Backlog, Next, Doing, and Done |
| Label | Lexend Medium | 34 | Ink | Links: global links, dates, week ranges, day numbers |
| Meta | Lexend Regular | 34 | Grey | Information: subtitle text, week numbers in the index, goal numbers, the current section's link |
| Note | Lexend Regular | 26 | Grey | Guidelines, weekday initials, calendar week numbers |

- A link differs from information in two ways: it is ink, and it is one weight heavier.
- Caslon Display is used only for the title. Atelier allows it from 40 CSS pixels up, which is about 95 points on Paper Pro. It has one weight.
- Letter spacing is the font's own.
- Text is optically centred in its cell. Its cap height is centred between the cell's two dot rows. The cap height comes from the text's own font. A title is centred in a band of two cells.
- Left-aligned text starts on a dot column. Right-aligned text ends on a dot column. Centred numbers are centred in their cell.
- Text on the same row shares one baseline.

### Colour

The journal uses four colours on a white page. The page has no background fill.

| Name | Value | Atelier token | Used for |
| --- | --- | --- | --- |
| Ink | `#2B2620` | `--atelier-ink` | Title, Heading, Label, scale circles |
| Grey | `#6F665A` | `--atelier-muted` | Meta, Note |
| Warm grey | `#9C9488` | None | Dots and every rule except the header rule |
| Terracotta | `#CC5E3C` | `--atelier-terracotta` | The header rule |

Warm grey is not an Atelier token. Atelier's hairline border would vanish on e-ink, so warm grey keeps the contrast of the earlier mid-grey dots and takes its hue from Grey. No other colour appears on any page.

## 5. Links

- **Ink text in the Label style can be tapped. Grey text cannot.** Headings are never links. The grey week numbers on the two indexes are the exception: they open their week.
- A tap area fills the full height of the text's cell and is at least two cells wide, about 14 × 7 mm.
- Every page can reach the Months & Weeks index, the Days index, and the Projects index in one tap.

## 6. Dates and weeks

- Titles use the full month name: **January 1st** and **January**.
- Ranges use short month names. Repeat the month only when it changes: **May 10 – 16** and **Dec 28 – Jan 3**.
- Weekdays appear in full in subtitles, as in **Friday**, and as initials in lists: **M T W T F S S**.
- Weeks run Monday to Sunday and use ISO week numbers, so they match phone and work calendars. The journal starts with Week 53, Dec 28, 2026 – Jan 3, 2027. Week 1 starts on Jan 4, and Week 52 ends on Jan 2, 2028. Links and page notes use the week's place in the journal, from 1 to 53, so the labels never collide.
- In the index, a week belongs to the month of its first day in 2027. A Monthly Log lists every week that includes one of its days.

## 7. Rules and marks

- The header rule is terracotta and 3 points wide. It is the one accent on the page.
- Every other rule is 2 points wide and warm grey. All rules are drawn on dot rows or dot columns.
- Use a rule only to separate groups: the header, weeks in a Monthly Log, the Kanban columns, and the writing lines on the Projects index.
- Circles for scales are 42 points across, about 4.6 mm, and centred in their cells. Their outline is ink and 2.5 points wide.

## 8. Page notes

The notes for every page were reviewed and accepted with Nikita on 2026-11-27. Three Monthly Log notes changed "beside" to "under" with the [monthly calendar design](008-monthly-calendar/spec.md).

- Page notes use the Note style and sit at the bottom. The last line is on cell row 32.
- Monthly Logs, weekly pages, and project boards have two lines. Daily pages and the Projects index have one. The indexes and notes pages have none.
- Every page has its own notes. No line repeats anywhere in the year. The notes live in [`preview/notes.py`](../preview/notes.py), and [`preview/page-notes.md`](../preview/page-notes.md) lists them for reading.
- The notes are useful first. They offer varied prompts, small method tips, nods to the calendar, and occasional public-domain quotes with accurate attributions.
- Voice: mostly a wise friend, with dry humour, stoic calm, and a little coaching. The theme is balance.
- August and September keep a steady, planned pace. October and November are the most encouraging. March 27 and December 25 are marked.
- Each line must fit the content width in Lexend Regular at 26 points with a 9% margin, which is 1,204 points.

## 9. Page layouts on the shared rules

- **Months & Weeks.** It has three columns, each seven cells wide: January–April, May–August, and September–December. Months are on cell rows 6–9 under **Months**. Weeks start on cell row 12 under **Weeks**. Each week has a grey number and an ink date range. Four five-cell columns would leave no gap after the longest ranges, such as **May 31 – Jun 6**.
- **Days.** It shows six calendars in two columns, starting at columns 2 and 15. Each calendar is nine rows tall: the month, weekday initials, and six week rows. A grey week number to the left of each row opens that week's plan.
- **Monthly Log.** It is a calendar of seven day columns, Monday to Sunday, each three cells wide. Weekday initials are on cell row 5. Each week has a row three cells tall, starting on cell row 6, with a rule above each week and below the last. A day's number is centred in the top-left cell of its box and opens its daily page. **Goals** is on cell row 26 in every month. The three goals sit side by side on cell rows 27–29, each seven cells wide.
- **Future Log.** It has three pages. The first two each have six month headings in two columns of ten cells, three rows of months, and seven open rows under each heading. The third page has **2028** and **Someday**, each followed by open writing space.
- **Weekly pages.** The body is open writing space.
- **Daily page.** The body is open writing space. Two scales of four circles sit at the right of the subtitle row, with one cell between them.
- **Projects index.** It has 12 slots, two cells each. A grey-ruled writing line follows each number. The number opens that board.
- **Project board.** It is a Kanban board with four columns. All four columns, Backlog, Next, Doing, and Done, are five cells wide, so the board spans columns 2 to 22. Equal columns of 21 cells would not land on dot columns. A rule runs under the headings, and vertical rules run to cell row 29. Three notes pages follow each board.

## 10. Page designs

Each page design follows these rules and adds only what is specific to that page.

- [Index](001-index/spec.md)
- [Monthly Log](002-monthly-logs/spec.md)
- [Weekly pages](003-weekly-reflections-and-plans/spec.md)
- [Daily page](004-daily-pages/spec.md)
- [Project pages](005-project-pages/spec.md)
- [Atelier style](007-atelier-style/spec.md)
- [Monthly calendar](008-monthly-calendar/spec.md)

## Preview

Run `python3 preview/journal_preview.py bujo-2027.pdf` to build the whole linked journal. The script uses Libre Caslon Display and Lexend from `preview/fonts/` and stops if one is missing. Add `--notes-sample` to render only a few pages for reviewing page notes.

## Review

Load the journal PDF on Paper Pro. Check that the links are easy to tap with a finger and that the 26-point notes are readable. Write a full week of entries in a Monthly Log to test the three-cell boxes, and make the checks in [`features/monthly-calendar-on-paper-pro.feature`](../features/monthly-calendar-on-paper-pro.feature). Then make the checks under [Check on Paper Pro](007-atelier-style/spec.md#check-on-paper-pro) in the Atelier style design.
