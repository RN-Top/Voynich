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
