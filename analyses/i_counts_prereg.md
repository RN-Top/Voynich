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
