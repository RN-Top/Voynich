# Are the "i-stroke" words counts or measurements? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea
Many Voynich words carry runs of little `i` strokes before a final `n`, `r`, `l` or `m` (`ain`, `aiin`, `aiiin`, `air`, `aiir`),
which look like Roman-numeral strokes (i, ii, iii). If they are counts or amounts, they should pile up where
measurements belong: the recipe pages (Currier B) and the pharmacy pages (Currier A). A and B are kept apart.

## Data
ZL3b, all text loci. **Count-like word** = a word containing one or more `i` followed by `n`, `r`, `l` or `m`
(regex `i+[nrlm]`). Rate = count-like words / all words.

## Tests
1. **B:** recipe pages (S) vs all other Currier B pages.
2. **A:** pharmacy pages (P) vs all other Currier A pages.
Statistic = rate on target pages minus rate on the other pages (words pooled).
Null: 10,000 shuffles of which pages are "target" within that language, keeping the number of target pages
(seed 20261219). One-sided: target pages have the higher rate. Holm-corrected together. **Supported if Holm p < 0.05.**

## Description only
The share of 1, 2, 3 and 4 strokes in each section.

---

## Results (added after the run, 2026-12-19)
Script: `analyses/i_counts_test.py`. Report: `output/i_counts_report.md`.

| Test | Target | Elsewhere | Holm p | Pass |
|---|---|---|---|---|
| 1. B: recipe pages vs other B pages | 0.229 | 0.159 | 0.0006 | **yes** |
| 2. A: pharmacy vs other A pages | 0.153 | 0.170 | 0.82 | no |

**Decision: supported (test 1).** In Currier B, i-stroke words are about 44% more common on the recipe pages than on
the other B pages: almost 1 word in 4.

Cautions, no decision: (1) this shows the words cluster where recipes are, as amounts would; it does not show they are
numbers, since a recipe-only vocabulary word (an ingredient, a verb like "take") would cluster the same way;
(2) the pharmacy pages (A) don't show it, so it is a recipe-page thing, not an "ingredients anywhere" thing;
(3) almost no word has more than 3 strokes (0–5% have 3, none have 4+), which fits small counts but would also fit a
spelling rule. Next step, if followed up: check whether the number of strokes changes from one recipe to the next
the way amounts would, rather than staying fixed.
