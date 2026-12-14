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

```
python3 preview/journal_preview.py bujo-2027.pdf
pdffonts bujo-2027.pdf
pdfinfo bujo-2027.pdf
```

The results go here when Build is done.

## Departures from the plan

None yet.
