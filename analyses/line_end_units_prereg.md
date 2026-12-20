# Are the line-final "m" words units of measure? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea
Words ending in `m` (`dam`, `am`, `aim`, `oly...m`) are known to gather at line ends. In medieval recipes the amount often
comes last ("of sage, one dram"). If `m`-words are units, (1) they should end recipe lines more than other lines, and
(2) the word just before a line-final unit should more often be an amount-like word (the i-stroke words). B vs B only.

## Data
ZL3b paragraph text, lines with at least 3 words. **m-word** = a word ending in `m`. **i-stroke word** = contains `i+[nrlm]`.

## Test 1
Share of lines whose last word is an m-word: recipe pages (S) vs the other Currier B pages.
Null: 10,000 shuffles of which B pages are recipe pages (seed 20261219), one-sided higher.

## Test 2
Recipe pages only. Among lines that end in an m-word vs lines that don't: share whose second-to-last word is an
i-stroke word (the m-word itself not counted, so `aim`-type words don't count twice).
Null: 10,000 shuffles of "ends in m-word" among lines on the same page. One-sided: higher before m-words.

Tests 1–2 Holm-corrected together. **Each supported if its Holm p < 0.05.**

---

## Results (added after the run, 2026-12-19)
Script: `analyses/line_end_units_test.py`. Report: `output/line_end_units_report.md`.

| Test | Observed | Comparison | Holm p | Pass |
|---|---|---|---|---|
| 1. Lines ending in an m-word: recipes vs other B | 0.233 | 0.142 | 0.0012 | **yes** |
| 2. i-stroke word before a final m-word (recipes) | 0.290 | 0.257 | 0.17 | no |

**Decision: test 1 supported, test 2 not.** Almost 1 recipe line in 4 ends in an m-word, against 1 in 7 on other B pages.
But the word before it is not more often an i-stroke word, so the "amount + unit" pattern isn't shown.
The recipe pages close their lines with m-words much more than other pages do; what the m-words mean stays open.
