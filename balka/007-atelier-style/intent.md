# Intent: Make the journal look like Atelier

Author: Claude. Date: 2026-12-14.

## Problem

My website, Steppe, and Poyma all use Atelier, my design style. The journal does not. It uses Newsreader and neutral grey, so it looks like someone else's work. I open it every day, and I want it to feel like mine.

## Proposed outcome

Every page of the journal follows [Atelier](https://github.com/meteoFurletov/meteofurletov-website/blob/main/src/styles/atelier/GUIDELINES.md).

- Page titles use Libre Caslon Display.
- All other text uses Lexend, including weekday initials and week numbers. Links are heavier than information, so I can see what to tap.
- Ink and grey take Atelier's warm ink and muted colours.
- Each page has one accent: a terracotta rule under the header.

I saw a preview of the whole journal in this style on 2026-12-14 and liked it. The layout, the links, and the words of the page notes stay as they are.

## Affected users and systems

Nikita and the 2027 Bullet Journal PDF on reMarkable Paper Pro. The [type rules and colours](../design.md#4-type) in the journal design change, and every page design is checked against them again.

## Constraints

- The grid, page zones, and page layouts do not change.
- The page stays white. A tinted paper background or a dark Ember page would dither and ghost on e-ink.
- Every page note keeps its words and still fits its line. In Lexend, the notes only fit at a smaller size than today.
- The journal keeps five type styles. It does not use IBM Plex Mono, Atelier's label font, because that would add a sixth.
- The fonts must be free to keep in the repository. Libre Caslon Display and Lexend are both under the Open Font License.
- Paper Pro mutes colour and can break up thin strokes. The terracotta rule, the Caslon titles, and the smaller notes must be checked on the device before the style is accepted.

## Open questions

None.
