# Atelier style build plan

Accepted by Nikita on 2026-12-14. See the [intent](intent.md), the [design](spec.md), and the scenarios in [`features/atelier-style.feature`](../../features/atelier-style.feature).

## What the work proves

Every scenario in `features/atelier-style.feature`. The repository has no scenario runner, so Build checks each one by hand or with a throwaway script and records the result under [Checks](#checks).

The scenarios in [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature) are Nikita's to run on the device. Build does not claim them.

## Files to change

| File | Change |
| --- | --- |
| `preview/fonts/` | Add the four font files and two licence files the design names. Remove the Newsreader files and their `OFL.txt`. Rewrite `README.md`. |
| `preview/journal_preview.py` | New fonts, colours, and type styles. Cap height read per font. The header rule in terracotta at 3 points. The current section's link in Meta. A missing font stops the build and names the file. The note check warns past the 9% margin. |
| `balka/design.md` | Sections 1, 4, 5, 7, 8, and 9, and the Preview and Review notes, as the design says. |

`preview/notes.py`, `preview/page-notes.md`, and the page designs 001 to 006 do not change.

## Order of work

1. Ask Nikita before downloading. The files are `LibreCaslonDisplay-Regular.ttf` (101 KB), `Lexend[wght].ttf` (176 KB), and the two `OFL.txt` files (4 KB each), from `github.com/google/fonts` at one commit.
2. Make the three Lexend files with `fonttools varLib.instancer` at weights 400, 500, and 600. Confirm that neither licence reserves a font name.
3. Change the script.
4. Build the journal from this commit and from `2588345`. Measure the table in the design again with the repository's fonts.
5. Change `balka/design.md`.
6. Go through the scenarios and record the results below.

Steps 3 and 5 do not need the font files, so they can be done before step 1 is answered. They are checked with stand-in fonts outside the repository until the real files arrive.

## Risks and rollback

- **Widths differ from the design.** The design measured Latin subsets. If a real font is wider and a line no longer fits, the finding returns to Design. Build does not change a size or a note on its own.
- **A character is missing.** The full fonts cover more than the subsets, so this is unlikely. The check is that the PDF shows no missing-glyph box in any note.
- **Rollback.** The change is one commit. Reverting it restores Newsreader and the old rules.

## Alternatives considered

- **Keep the font fallback.** Rejected by the design: a stand-in font would hide a wrong build.
- **Leave the note check at the content width.** The design sets a 9% margin, so the check uses it. A line past the margin is reported, not cut.
- **Subset the fonts to the characters the journal uses.** Smaller files, but a changed font needs more care with the licence and breaks when a note gains a new character.

## Checks

Checked on 2026-12-14 against the working tree on top of commit `a1249ce`, with the fonts now in `preview/fonts/`.

```
python3 preview/journal_preview.py bujo-2027.pdf
pdffonts bujo-2027.pdf
pdfinfo bujo-2027.pdf
```

The repository has no scenario runner, so no Gherkin ran. Each scenario in `features/atelier-style.feature` was checked with a throwaway script that is not in the repository. The script read the built PDF with PyMuPDF. It also recorded every string, rule, circle, and link the build draws, for this build and for the build from commit `2588345`, and compared the two.

| Scenarios | Result |
| --- | --- |
| The journal embeds only the Atelier fonts | Pass. `pdffonts` lists the four fonts and no other. |
| Each type style has one font, size, and colour; five styles and no others | Pass. All 6,923 drawn strings and all text spans in the PDF match the five styles. |
| The link for the current section is information | Pass. |
| A title and other text are centred by their own cap height | Pass. 0.690 for Caslon Display and 0.700 for Lexend, read from the font files. |
| Global links sit on the title baseline | Pass. |
| The header rule is the one accent; every other rule is warm grey | Pass on the Project 1 board. |
| The dots are warm grey | Pass. One grid of 910 dots, 2.2 points in radius. |
| The scale circles take the new ink | Pass. |
| The page stays white | Pass. The four colours are the only ones on all 538 pages, and no page has a fill. |
| The journal keeps its pages and links | Pass. 538 pages with the same text in the same order, 3,550 links, and each opens the same page. |
| The layout does not move | Pass. No text changed its cell row. 1,866 strings start on the same dot column, 538 end on the same one, and 1,336 are centred in the same cell. All 645 rules and 2,920 circles are in the same place. |
| A tap area keeps its size | Pass. The narrowest tap area in the journal is 126 points wide. |
| The notes keep their words | Pass. Both files are identical to commit `2588345`. |
| Every note fits its line | Pass. The widest line is the October line at 1,196 points. The next is 1,184. The build prints no warning. |
| The longest title, week range, daily subtitle, and day number fit | Pass. See the widths below. |
| The fonts folder holds the Atelier fonts and their licences | Pass. |
| A missing font stops the build | Pass. With `Lexend-Medium.ttf` moved away the build names it, exits, and writes no file. |

Every character the journal draws has a glyph in its font. The PDF is 1.35 MB. The build used reportlab 5.1.3.

The design's table, measured again with the fonts in the repository. Seven rows match the design. Two are narrower than it says, so everything fits.

| Page | Tightest text | Design (pt) | Measured (pt) | Room (pt) |
| --- | --- | ---: | ---: | ---: |
| Every page | Title **Week 30 Action Plan** plus the global links | 1,237 | 1,236 | 1,323 |
| Months & Weeks | Week range **May 31 – Jun 6** | 250 | 250 | 378 |
| Days | Heading **September** | 219 | 219 | 504 |
| Monthly Log | August subtitle, with six weeks | 959 | 959 | 1,323 |
| Monthly Log | Day number **24** | 40 | 40 | 63 |
| Future Log | Subtitle, on its three pages | 880 | 874 to 875 | 1,323 |
| Daily page | Subtitle for Wednesday, September 22nd, before the scales | 613 | 613 | 756 |
| Project board | Heading **Backlog** | 163 | 163 | 315 |
| Pages with notes | Widest of 632 lines | 1,196 | 1,196 | 1,204 |

The design's 880 for the Future Log counted all three parts of the subtitle as links. The current part is grey and one weight lighter, so the real width is smaller.

Not checked: anything on Paper Pro. The scenarios in `features/atelier-style-on-paper-pro.feature` are still open.

## Departures from the plan

- **Order.** The script and `balka/design.md` were changed before the fonts were downloaded, and checked with stand-in fonts first. Every result above comes from the real fonts.
- **Lexend's licence reserves a name.** The design expected neither licence to reserve one. Lexend's reserves "RevReading Lexend". The instances are named Lexend, which is not reserved, so the design's conclusion holds. The fonts README records this.
- **Instance names.** The Lexend files were made with `--update-name-table`, so each file names its own weight.
- **Helvetica.** reportlab names Helvetica in every PDF unless the canvas starts in another font. The canvas now starts in Lexend Regular, so the PDF names only the four fonts.
- **Shared design.** The first line of `balka/design.md` now says when type and colour changed, and its list of page designs links to the Atelier design.
- **Section 3 of the shared design.** The design says section 3 does not change. One sentence in it did: the link for the current section "is grey" became "uses Meta". The design's type rules require this, so the shared design is right and the design's list of sections was one short.

The last departure and the table of widths were added after [Test](test.md) found them missing.
