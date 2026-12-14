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

The results go here when Build is done.

## Departures from the plan

None yet.
