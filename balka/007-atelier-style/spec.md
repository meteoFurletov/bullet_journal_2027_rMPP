# Atelier style design

Accepted by Nikita on 2026-12-14. Not yet checked on Paper Pro. See the [Atelier style intent](intent.md) and the [shared journal design](../design.md).

This design changes how the journal looks. It does not change where anything sits, what a link opens, or what a note says. Build moves the rules below into `balka/design.md`.

## Type

These rules replace [section 4](../design.md#4-type). There are five styles and no others.

| Style | Font | Size (pt) | Colour | Used for |
| --- | --- | ---: | --- | --- |
| Title | Libre Caslon Display Regular | 96 | Ink | One per page |
| Heading | Lexend SemiBold | 40 | Ink | Sections: Months, Weeks, Goals, calendar months, and Backlog, Next, Doing, and Done |
| Label | Lexend Medium | 34 | Ink | Links: global links, dates, week ranges, day numbers |
| Meta | Lexend Regular | 34 | Grey | Information: subtitle text, week numbers in the index, goal numbers |
| Note | Lexend Regular | 26 | Grey | Guidelines, weekday initials, calendar week numbers |

- **Ink** is `#2B2620`, Atelier's ink. **Grey** is `#6F665A`, Atelier's muted. The page designs keep the word grey, so their wording does not change.
- A link differs from information in two ways: it is ink, and it is one weight heavier.
- The link for the current section in the header uses Meta. It is information, not a link. In the preview of 2026-12-14 it was Medium in grey, which would be a sixth style.
- Caslon Display is used only for the title. Atelier allows it from 40 CSS pixels up, and one point is one pixel on Paper Pro, so the limit is about 95 points. A 40-point heading is too small for it.
- Caslon Display has one weight. Titles are lighter than today.
- Letter spacing is the font's own. Atelier's tighter heading tracking is not applied.
- Text is optically centred in its cell by the cap height of its own font. The script reads it from each font file: 0.69 of the size for Caslon Display and 0.70 for Lexend. A title is centred in a band of two cells.
- The alignment rules stay. Left-aligned text starts on a dot column, right-aligned text ends on one, centred numbers are centred in their cell, and global links sit on the title baseline.

On Paper Pro, 26 points is about 2.9 mm, or 8 points in print. Today's notes are 30 points, about 9.4 in print.

## Colour

The journal uses four colours on a white page. Colours are set as RGB.

| Name | Value | Atelier token | Used for |
| --- | --- | --- | --- |
| Ink | `#2B2620` | `--atelier-ink` | Title, Heading, Label, scale circles |
| Grey | `#6F665A` | `--atelier-muted` | Meta, Note |
| Warm grey | `#9C9488` | None | Dots and every rule except the header rule |
| Terracotta | `#CC5E3C` | `--atelier-terracotta` | The header rule |

- Warm grey is not an Atelier token. Atelier's hairline border, `#E2D6BF`, has a contrast of about 1.4 against white and would vanish on e-ink. Warm grey keeps the contrast of today's dots, about 3.0, and takes its hue from Grey.
- The page has no background fill. Atelier's paper and Ember grounds are not used, as the intent requires.
- No other colour appears on any page. Saffron, olive, petrol, and clay are not used.

## Dots, rules and marks

These lines replace the matching lines in [section 1](../design.md#1-canvas-and-grid) and [section 7](../design.md#7-rules-and-marks).

- Dots are 2.2 points in radius and warm grey.
- The header rule is terracotta and 3 points wide. It is the one accent on the page.
- Every other rule is 2 points wide and warm grey.
- All rules are still drawn on dot rows or dot columns, in the same places as today.
- Scale circles keep their size and their 2.5-point outline. The outline takes the new ink.

## Other lines in the shared design

- **[Section 5](../design.md#5-links).** "Regular ink text can be tapped" becomes "Ink text in the Label style can be tapped." Grey text still cannot be tapped. The grey week numbers on the two indexes open their week, as they do today.
- **[Section 8](../design.md#8-page-notes).** The last rule becomes: each line must fit the content width in Lexend Regular at 26 points with a 9% margin, which is 1,204 points. See the open questions.
- **[Section 9](../design.md#9-page-layouts-on-the-shared-rules).** The index keeps three columns. The reason changes: four five-cell columns would leave no gap after the longest ranges, such as **May 31 – Jun 6**.
- **Preview.** The script uses Libre Caslon Display and Lexend from `preview/fonts/`.
- **Review.** Check the 26-point notes, not the 30-point notes. Add the checks under [Check on Paper Pro](#check-on-paper-pro).

Sections 2, 3, and 6 do not change.

## Page designs

I checked every page design against the new rules. None needs a change. The widths below were measured with Latin subsets of the two fonts and must be measured again in Build with the fonts in the repository.

| Page | Tightest text | Width (pt) | Room (pt) |
| --- | --- | ---: | ---: |
| Every page | Title **Week 30 Action Plan** plus the global links | 1,237 | 1,323 |
| Months & Weeks | Week range **May 31 – Jun 6** | 250 | 378 |
| Days | Heading **September** | 219 | 504 |
| Monthly Log | August subtitle, with six weeks | 959 | 1,323 |
| Monthly Log | Day number **24** | 40 | 63 |
| Future Log | Subtitle | 880 | 1,323 |
| Daily page | Subtitle for Wednesday, September 22nd, before the scales | 613 | 756 |
| Project board | Heading **Backlog** | 163 | 315 |
| Pages with notes | Widest of 632 lines | 1,196 | 1,204 |

The widest note line is "Keep goals gentle. If October gets heavy, one finished goal is a good month. You're doing fine." No other line passes 1,184 points.

The journal still has 538 pages and 3,550 links. A tap area is still the full height of its cell and at least two cells wide.

## Fonts in `preview/fonts/`

Build replaces the Newsreader files with these.

| File | Source |
| --- | --- |
| `LibreCaslonDisplay-Regular.ttf` | [`ofl/librecaslondisplay`](https://github.com/google/fonts/tree/main/ofl/librecaslondisplay) in Google Fonts, unchanged |
| `Lexend-Regular.ttf` | Static instance at weight 400 of `Lexend[wght].ttf` in [`ofl/lexend`](https://github.com/google/fonts/tree/main/ofl/lexend) |
| `Lexend-Medium.ttf` | The same, at weight 500 |
| `Lexend-SemiBold.ttf` | The same, at weight 600 |
| `OFL-LibreCaslonDisplay.txt` | `OFL.txt` from `ofl/librecaslondisplay` |
| `OFL-Lexend.txt` | `OFL.txt` from `ofl/lexend` |
| `README.md` | Rewritten. It names each file, its source, the Google Fonts commit, and how the Lexend instances were made |

- `Newsreader-Regular.ttf`, `Newsreader-SemiBold.ttf`, and the Newsreader `OFL.txt` are removed.
- This follows what was done for Newsreader. The three Lexend files are made with fontTools, because reportlab cannot pick a weight from a variable font.
- Each family has its own copyright line, so each keeps its own licence file. Neither licence reserves a font name, so the instances may keep the name Lexend. I read this in the licence copies that ship with the local `@fontsource` packages. Build confirms it against the Google Fonts files.
- Getting the files is a download. Build asks Nikita before it downloads anything.
- If a font file is missing, the script stops and names the file. The Crimson Text fallback is removed. A serif stand-in would hide a wrong build.

## Check on Paper Pro

Nothing has been checked on the device. Nikita makes these checks with the whole built journal before the style is accepted. They are in [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature).

1. **Header rule.** It reads as terracotta, not as grey or brown. It is a solid line with no speckle.
2. **Caslon titles.** The thin strokes are whole. Check **Months & Weeks**, **Week 53 Action Plan**, and **January 1st**.
3. **Notes.** The 26-point notes read easily at writing distance. Check the long October line, the weekday initials, and the calendar week numbers.
4. **Links against information.** A link and grey text beside it look different at a glance. Check **Friday · Week 53 · January**.
5. **Warm ink and warm grey.** Text edges are crisp. Dots and rules look grey, with no colour speckle.
6. **Refresh.** Turning a page or tapping a link is no slower than in the current journal and flashes no more.

If a check fails, the finding returns to Design.

## Acceptance scenarios

- [`features/atelier-style.feature`](../../features/atelier-style.feature) covers the built PDF and the repository.
- [`features/atelier-style-on-paper-pro.feature`](../../features/atelier-style-on-paper-pro.feature) covers the device.

The repository has no scenario runner. The scenarios are a manual checklist. They have not been run.

No scenarios existed before this change. The page designs 001 to 006 have none, so nothing in `features/` covers their layouts, links, or notes. This change adds scenarios only for what the intent says must stay the same: page count, links, tap areas, and note wording, compared with the build from commit `2588345`. It does not add scenarios for the layouts themselves.

## Delivery and maintenance

This change does not affect how the journal is built or loaded. The command and the output file are the same. The PDF grows from about 1.32 MB to about 1.36 MB.

## Open questions

None. Nikita accepted the design as drafted, which settles the two questions the draft raised.

1. **Note margin.** Notes are 26 points with a 9% margin. At 26 points one line is 1,196 points wide, 5 points over a 10% margin, and the intent keeps the words. The other choice was 25-point notes with the 10% margin.
2. **Font source.** The fonts come from Google Fonts, which needs a download in Build. The other choice was to convert the Latin web subsets in the local `@fontsource` packages, version 5.3.0, which are cut-down fonts from an npm package.
