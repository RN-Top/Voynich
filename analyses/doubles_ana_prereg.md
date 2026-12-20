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

---

## Results (added after the run, 2026-12-19)
Script: `analyses/doubles_ana_test.py`. Report: `output/doubles_ana_report.md`.

`ee` passes (Holm 0.001): 18.4% of words on the recipe pages vs 11.3% on other B pages. `ll` leans the same way
(Holm 0.085); `oo`, `ss`, `dd` don't. **Decision: `ee` passes.**

Cautions, no decision: `ee` is not one word but a piece of many common words (`qokeey`, `qokeedy`, `okeey`, `cheey`),
86% of them mid-line. So like the i-strokes, it marks the recipe pages' own vocabulary rather than a single "equal
parts" word. A true *ana* would be one short, frequent word sitting after a run of ingredient words; no such single word
is shown here. Note the link to the near-twin test: its most common change was an added or dropped `e`
(`qokedy` / `qokeedy`), and the `ee` forms are what the recipe pages favour.
