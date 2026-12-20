# Do the i-strokes behave like amounts? Are there counts on the zodiac and star pages? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Background
i-stroke words (`i+[nrlm]`) are 44% more common on the recipe pages than on other Currier B pages
(i-counts test, Holm 0.0006). That fits amounts but also any recipe-only word.

## Test 1: does the number of strokes depend on the recipe?
Recipe section (S), paragraph text. One paragraph = one recipe entry (ends at `<$>`).
For each i-stroke word, its **frame** = the word with the stroke run replaced by a placeholder (`aiin`, `ain` → `a_n`).
If strokes were amounts, the choice of 1, 2 or 3 strokes would depend on the recipe, so two tokens of the same frame in
the **same entry** would agree on the stroke count more often than tokens of that frame elsewhere **on the same page**.
Measure: share of same-frame token pairs within an entry that have the same stroke count.
Null: 10,000 shuffles of stroke counts among tokens of the same frame **on the same page** (seed 20261219), which keeps
page-level habits and spelling contexts. One-sided: within-entry agreement is higher.
(Caution stated now: a scribe's short-range habits could also raise agreement; a pass means "entry-specific", not proof of numbers.)

## Test 2 and 3: counts on the zodiac and star pages?
Same rate as the i-counts test (count-like words / all words, all text loci), target pages vs other pages of the
**same Currier language**; pages with no `$L` are left out.
2. Zodiac pages (Z) vs other pages of the same language.
3. Astronomical/star pages (C) vs other pages of the same language.
Null: 10,000 shuffles of target labels within each language, pooled into one statistic (rate difference, words pooled).
One-sided: higher on target pages.

Tests 1–3 Holm-corrected together. **Each supported if its Holm p < 0.05.**

## Amendment before running (2026-12-19)
Checked before any test was run: the zodiac (Z) and star/astronomical (A, C) pages have **no Currier language** (`$L`)
in ZL3b, so tests 2–3 as written would have no target pages. Changed to:
2. Zodiac pages (Z) vs **all other pages** (the A/B rule can't be applied; stated as a limitation).
3. Star/astronomical pages (A and C) vs all other pages.
Added at Erin's request: 4. **Bath pages** (B section) vs other Currier B pages, **excluding the recipe pages**.
Same null method (10,000 label shuffles, one-sided higher); tests 1–4 Holm-corrected together.

---

## Results (added after the run, 2026-12-19)
Script: `analyses/i_counts2_test.py`. Report: `output/i_counts2_report.md`.

| Test | Observed | Comparison | Holm p | Pass |
|---|---|---|---|---|
| 1. Same stroke count within a recipe | 0.602 | 0.618 | 1.00 | no |
| 2. Zodiac pages vs all others | 0.135 | 0.179 | 1.00 | no |
| 3. Star pages vs all others | 0.139 | 0.181 | 1.00 | no |
| 4. Bath pages vs other B pages | 0.141 | 0.176 | 1.00 | no |

**Decision: none supported.** The stroke count does not depend on the recipe, and the zodiac, star and bath pages
have *fewer* i-stroke words than average. So the i-stroke words are a recipe-page feature, but they do not behave
like amounts that change from recipe to recipe; a recipe-only word (or word ending) fits better than numbers.
