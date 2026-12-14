# Atelier style test

Verified by Claude in a fresh session on 2026-12-14. The stage owner is Nikita. See the [intent](intent.md), the [design](spec.md), the [build plan](plan.md), and the scenarios in [`features/atelier-style.feature`](../../features/atelier-style.feature).

## Result

The built journal does what the design says. Every scenario in `features/atelier-style.feature` holds.

No finding is open. The first pass, on commit `beb19f8`, found two. Both were about what `plan.md` records, and neither changed the PDF. Build corrected them in commit `a6446a6`. I checked that commit, and both are resolved.

The scenarios were reviewed by hand. The repository has no scenario runner, so no Gherkin ran.

Nothing was checked on Paper Pro. The scenarios in [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature) are still open. They are Nikita's.

## What was checked

- **Revision.** The full check ran on commit `beb19f8` on `main`. The working tree was clean. The correction is commit `a6446a6`, which is now `main` and `origin/main`. See [Check of the correction](#check-of-the-correction) for what was checked again.
- **Old journal.** The build from commit `2588345`.
- **Builds.** Both commits were exported with `git archive` to a folder outside the repository. Each was built there with `python3 preview/journal_preview.py <output.pdf>`. Nothing was written into the repository except this file.
- **Tools.** Python 3.13.13, reportlab 5.1.3, PyMuPDF 2.2, fontTools 4.69.1, and poppler 24.02.0, in a virtual environment outside the repository.
- **Checks.** I wrote my own scripts. I did not use Build's script. The scripts read the two PDFs with PyMuPDF: every string, rule, circle, dot, link, and colour operator on all 538 pages. Widths and cap heights were read again from the font files with fontTools.
- **Evidence.** The scripts and their output are in the shared notes folder of this group of sessions, under `007-test/`. That folder is outside the repository. `verify.txt` holds the output.

## Scenarios

Each row was checked by hand with the scripts above. "All pages" means the check also ran on every page, not only the page the scenario names.

| Scenario | Result | Observed |
| --- | --- | --- |
| The journal embeds only the Atelier fonts | Pass | `pdffonts` lists Libre Caslon Display Regular, Lexend Regular, Lexend Medium, and Lexend SemiBold. All four are embedded subsets. No Newsreader and no Helvetica. |
| Each type style has one font, size, and colour | Pass | All seven examples match. The Days page has 42 weekday initials and 30 calendar week numbers, all Lexend Regular 26 in `#6F665A`. |
| The journal has five type styles and no others | Pass | 6,923 strings. Five sets of font, size, and colour: 538 Title, 88 Heading, 3,489 Label, 1,666 Meta, 1,142 Note. |
| The link for the current section is information | Pass | **Index** on Months & Weeks is Lexend Regular 34 in `#6F665A`. **Days** and **Projects** are Lexend Medium 34 in `#2B2620`. All pages: a grey global link has no tap area, and an ink one has. |
| A title is centred by the cap height of Caslon Display | Pass | The top of the M is 29.88 points below dot row 1. The baseline is 29.88 points above dot row 3. Cap height is 0.690. |
| Other text is centred by the cap height of Lexend | Pass | 17.50 points above and below for **Months**. Cap height is 0.700. All pages: every string is centred by its own font's cap height. |
| Global links sit on the title baseline | Pass | All four baselines are at 168.12 points from the top. All pages: the same. |
| The header rule is the one accent | Pass | On the Project 1 board: `#CC5E3C`, 3 points, dot row 4, column 2 to column 23. Nothing else on the page is that colour. All pages: one such rule each. |
| Every other rule is warm grey | Pass | The rule under the headings and the three vertical rules are `#9C9488` and 2 points. All pages: 645 rules, 538 terracotta and 107 warm grey, all on dots. |
| The dots are warm grey | Pass | Every page has 910 dots, 26 by 35, 63 points apart, `#9C9488`, 2.2 points in radius. |
| The scale circles take the new ink | Pass | Eight circles on January 1st, `#2B2620` outline, 2.5 points, no fill. All pages: 2,920 circles, the same. |
| The page stays white | Pass | The content streams of all pages and the dot grid set only the four colours. No page has a rectangle, an image, or any other filled shape. |
| The journal keeps its pages and links | Pass | 538 pages. Every page has the same strings in the same order as the old journal. 3,550 links. Each opens the same page number as the same link in the old journal, sits on the same rows, and covers the same words. |
| The layout does not move | Pass | No string changed its cell row. 1,866 strings start on the same dot column, 538 end on the same one, and 1,336 are centred in the same place. All 645 rules, 2,920 circles, and the dot grid are where they were. See note 2. |
| A tap area keeps its size | Pass | Day **1** on the January log: 126 by 63 points. All pages: every tap area is 63 or 126 points tall, sits on dot rows, and is at least 126 points wide. |
| The notes keep their words | Pass | `preview/notes.py` and `preview/page-notes.md` have the same Git blob IDs as in `2588345`. |
| Every note fits its line | Pass | The build prints no warning. 632 note lines. The widest is the October line at 1,196.21 points. The next is 1,183.68. The limit is 1,204. |
| The longest title clears the global links | Pass | 86.55 points between **Week 30 Action Plan** and **Index**, which is 1.37 cells. No page has a smaller gap. See note 1. |
| The longest week range stays in its column | Pass | **May 31 – Jun 6** is 249.56 points wide and ends 128.44 points before the next column. It is the widest of the 53 ranges. |
| The longest daily subtitle clears the scales | Pass | 612.65 points wide. It ends 152.81 points before the first circle. No daily page has less. |
| A day number fits its cell | Pass | **24** is 40.22 points wide. No centred number is wider. |
| The fonts folder holds the Atelier fonts and their licences | Pass | The folder holds exactly the seven files. The README names the source of each font file. |
| A missing font stops the build | Pass | Checked in a copy outside the repository. The build prints "Missing from preview/fonts/: Lexend-Medium.ttf. No journal was written.", exits with status 1, and writes no file. |

Other checks, beyond the scenarios:

- Every character the journal draws has a glyph in its font. No missing-glyph box is drawn.
- No two strings on one baseline overlap. No text crosses a circle or a vertical rule. All text stays between columns 2 and 23, measured by its advance width.
- `--notes-sample` still builds 14 pages with the same four fonts.
- A second build gives the same page content.
- The PDF is 1,351,078 bytes. The old one is 1,319,592.

I looked at rendered pages on screen: Months & Weeks, Days, the October Monthly Log, Week 30 Action Plan, January 1st in both journals, and the Project 1 board. They look as the design describes. Nothing overlaps or is cut off.

## Documents

- **Scenarios and design.** Both feature files, `spec.md`, and `intent.md` are the same as in the design commit `b854a2e`. No check was weakened, skipped, or removed.
- **Page designs.** The designs 001 to 006 and the root `README.md` did not change.
- **`balka/design.md`.** Sections 1, 4, 5, 7, 8, and 9 and the Preview and Review notes say what the design says. The type table and the colour table match the design's tables. Section 3 also changed. See finding 1.
- **Atelier.** `#2B2620`, `#6F665A`, and `#CC5E3C` are `--atelier-ink`, `--atelier-muted`, and `--atelier-terracotta` in the local clone of the website. `#E2D6BF` is its border colour, as the design says.

## Fonts

- `LibreCaslonDisplay-Regular.ttf`, `OFL-LibreCaslonDisplay.txt`, and `OFL-Lexend.txt` have the same Git blob IDs as the files in `google/fonts` at commit `99c71a05dd6b9e1224bd42d3ecef52ad91f72f65`. I read the IDs from the GitHub API. They are unchanged copies.
- The variable font that Build downloaded is still in Build's scratch folder. Its blob ID matches `ofl/lexend/Lexend[wght].ttf` at that commit. I ran the three commands in the README on it with fontTools 4.69.1. Every table in each result is the same as in the repository's file, except the timestamp and checksum in `head`.
- The versions are 1.100 and 1.007, as the README says. The weight classes are 400, 500, and 600. The three Lexend files are static.
- Both licence files are the SIL Open Font License 1.1. Lexend's reserves the name "RevReading Lexend". The instances are named Lexend, Lexend Medium, and Lexend SemiBold. Libre Caslon Display's licence reserves no name.

## Departures in `plan.md`

| Departure | Real? | Harmless? |
| --- | --- | --- |
| Order of work | Cannot be checked from the repository. | Yes. All my results come from the real fonts. |
| Lexend's licence reserves a name | Yes. It is the first line of `OFL-Lexend.txt`. | Yes. No file uses the reserved name. |
| Instance names | Yes. Each file's name table gives its own weight. The flag is needed to reproduce the files. | Yes. |
| Helvetica | Yes. The old PDF names Helvetica. The new one starts in Lexend Regular and names four fonts. | Yes. The first scenario needs it. |
| Shared design | Yes. The first line and the list of page designs changed as described. | Yes. |
| Section 3 of the shared design, added in `a6446a6` | Yes. One sentence changed, as the departure says. | Yes. The new sentence follows the design's type rules. |

## Findings

Both were documentation findings, so they returned to Build. Both are resolved in commit `a6446a6`. The text below describes commit `beb19f8`.

1. **Resolved. Section 3 of `balka/design.md` changed, and no record said so.** The design says "Sections 2, 3, and 6 do not change". The plan lists sections 1, 4, 5, 7, 8, and 9. Build changed one sentence in section 3: "The link for the current section is grey and cannot be tapped" became "uses Meta and cannot be tapped". The departures do not list this. The new sentence agrees with the design's type rules, so the shared design is right. Evidence: `git diff 2588345 beb19f8 -- balka/design.md`, line 32.
2. **Resolved. `plan.md` said the widths match the design's table "to the point". Two rows did not, and the new measurements were not recorded.** The plan's step 4 says to measure the table again.
   - **Week 30 Action Plan** plus the global links is 1,236.45 points. The design says 1,237.
   - The Future Log subtitle is 874.00, 874.34, and 875.26 points on its three pages. The design says 880. The width is 880.02 when all three parts are Label, so the design did not count the grey current part.
   - Both are narrower than the design says, so everything fits. The other seven rows match.

## Check of the correction

Checked on 2026-12-14 against commit `a6446a6`, "Record the missed departure and the measured widths in the Atelier build plan". It is `main` and `origin/main`.

- **What the commit changes.** Only `balka/007-atelier-style/plan.md` and `balka/todo.md`. `preview/`, `features/`, `spec.md`, `intent.md`, `balka/design.md`, the page designs 001 to 006, and the root `README.md` have the same Git IDs as in `beb19f8`. The scenarios and `spec.md` are still the same as in the design commit `b854a2e`.
- **The PDF.** I built the journal from `a6446a6`. All 538 pages have the same content and links as the build from `beb19f8`. So the scenario results above hold for `a6446a6` too.
- **Finding 1.** The departures now list the changed sentence in section 3. The entry says what changed and why. It matches the diff of `balka/design.md`.
- **Finding 2.** The words "to the point" are gone. The Checks section now has the design's table with a column of measured widths. All nine measured widths agree with mine after rounding: 1,236, 250, 219, 959, 40, 874 to 875, 613, 163, and 1,196. The room column is the design's. The plan's reason for the design's 880 is right: it is the width with all three parts as links.
- **reportlab.** `plan.md` now says the build used reportlab 5.1.3. Build's leftover environment holds that version. It is the version I used.
- **`balka/todo.md`.** It has two new items, for the two observations under [Outside this change](#outside-this-change). Both say what I observed. The 61 overlaps on the Monthly Logs are all on the subtitle row.

No new finding.

## Notes

These are not findings. They may help on the device or in a later design.

1. **"At least one cell is empty".** I read this as one cell of width, as in "One cell separates each link". The gap is 1.37 cells. It does not line up with the grid: the title ends at column 14.57 and **Index** starts at column 15.94, so no whole grid cell is empty.
2. **Eight flowing strings.** In the old journal, **Future Log** on seven Monthly Logs ended within 0.03 points of dot column 17, and **Reflection** on one weekly plan was centred on a half cell. Both were chance. These strings follow the words before them and are not aligned to the grid. They moved with the new widths, as every flowing string did. Build's counts and mine agree without them.
3. **Caslon ink left of column 2.** A title starts on column 2, but the ink of some first letters hangs past it: J by 5.2 points, A by 3.4, and W by 2.1. This comes from the font. It is worth a look in the title check on Paper Pro.
4. **`STAT` table.** The three Lexend instances keep a `STAT` table from the variable font. It has no effect here.

## Outside this change

Both are now items in [`balka/todo.md`](../todo.md).

- 417 pairs of neighbouring tap areas overlap, on the Days pages and in the Monthly Log subtitles. The old journal has the same 417. This change did not cause them.
- No link opens the second or third notes page of a project. The old journal is the same.

## Not checked

- Anything on Paper Pro: colour, thin strokes, note size, link contrast, and refresh.
- The order in which Build worked.
