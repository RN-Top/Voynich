# Pre-registration: do -dy words sit in fixed places, like a measure in a recipe?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's)

If -dy marks something like a measure or quantity, as in a recipe ("a dram", "a handful"), it should sit in steady
places: in the same part of each line, or of each recipe entry.

## Data

ZL3b paragraph text (loci starting with P), words as in `plant_star_test.py`; a -dy word = a word ending in dy.
Lines of at least 4 words. Recipe entries = paragraphs on the star-paragraph pages (ZL3b section `$I=S`,
f103r–f116r); a paragraph starts at each locus `@P` or `*P` (ZL3b's paragraph-start marks) — as written there.

## Tests (shuffle words within their line or entry, 1,000 times, seed 20261218; Holm over 2; pass if corrected p < 0.01)

1. **Line position (whole book).** Where -dy words fall: first word, second word, middle, last word. Statistic =
   chi-square of the -dy counts in those four places against the counts expected after shuffling words within each line.
2. **Entry position (recipe pages).** Share of -dy among the first 3 words of each entry minus its share in the rest
   of the entry. Two-sided.

## Caution stated in advance

Voynich lines are known to have position rules for many signs (line starts and ends differ), so test 1 passing would
show -dy is position-bound like other parts of the script, not that it is a measure. Test 2 is closer to the recipe
idea.

---
Amendments (dated, below this line only):

**2026-12-17, correction before running.** On the star-paragraph pages ZL3b marks paragraph *ends* with `<$>` (285 on
f103r–f116r) and paragraph-start loci (`@P`, `*P`) only 13 times. So an entry = the words from one `<$>` (or the
start of a page) to the next `<$>`. The section is all pages with `$I=S` (25 pages, including f58r/f58v). Nothing
else changes.

**2026-12-17, results** (`analyses/dy_position_test.py`; report `output/dy_position_report.md`).
- 1 Line position: **supported** (chi-square 62.7 vs 2.2 shuffled; p ≤ 0.001, the smallest 1,000 shuffles can give;
  Holm 0.002). -dy words avoid the first word of a line (0.77 of the shuffled expectation), are slightly rarer second
  and last (0.94, 0.91), and slightly commoner in mid-line (1.06). As stated in advance, this shows -dy follows the
  script's known line-position rules; it does not show a measure.
- 2 Recipe entries: -dy share in the first 3 words 0.196 vs 0.187 in the rest; p = 0.75. **Not supported:** -dy has
  no fixed place in a recipe entry.
