# Is there a double-letter word for "equal parts" (āā, *ana*)? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea
Medieval recipes use *ana*, often written `āā`, "of each, equal parts", constantly. If the Voynich recipe pages had such a
mark, a double letter might pile up on the recipe pages. Erin's rule: compare B with B.

## Data
ZL3b, all text loci. Double letters counted in the whole corpus first (only the count of each double was looked at):
`ee` 4,890, `ii` 4,584, `hh` 100, `oo` 81, `ss` 32, `ll` 27, `dd` 26, others ≤ 5.
Tested: `ee`, `oo`, `ss`, `ll`, `dd`. Left out: `ii` (already tested in the i-counts tests) and `hh` (an artefact of how
ligatures like `cphh` are transcribed).

## Test
For each double: rate of words containing it on the recipe pages (S) vs the other Currier B pages.
Null: 10,000 shuffles of which B pages are recipe pages (seed 20261219), one-sided higher.
Holm-corrected over the 5 doubles. **A double passes if its Holm p < 0.05.**

## Description only
For any double that passes: where its words sit in a recipe line (start, middle, end), since *ana* comes after the
ingredients and before the amount.
