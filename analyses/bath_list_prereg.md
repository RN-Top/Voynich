# Pre-registration: are the bath entries ingredient lists?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's)

Medieval medicinal baths were made by boiling herbs in water; an expert's note would just list the ingredients.
`bath_open_prereg.md` found no repeated phrases on the bath pages, which fits a list. A list makes one more
prediction: an ingredient is named once per entry, so the same word should **rarely repeat inside one entry**, while
appearing across many entries. Running prose does the opposite: words cluster, repeating inside the same passage.

## Data

Bath entries as in `bath_guide_prereg.md` (ZL3b `$I=B`, paragraph text, entries ending at `<$>`, at least 5 words).

## Statistic

R = total within-entry repeats = sum over entries of (words in the entry − different words in the entry).

## Null and decision

Shuffle all bath word tokens among the entries, keeping each entry's length (10,000 shuffles, seed 20261218).
**List-like (supported)** if R is lower than the shuffled values, one-sided p < 0.01. If R is instead higher
than shuffled, the entries repeat words more than chance, like running text, and the list idea is not supported.

## Descriptive

The same ratio (observed R ÷ shuffled mean) for the herbal and recipe sections, and for Apicius cut into entries of the
bath entries' median length.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/bath_list_test.py`; report `output/bath_list_report.md`).
- Bath entries repeat words *more* than chance: 1,695 within-entry repeats vs 1,409 shuffled (ratio 1.20), p = 0.0001
  for "more". **The ingredient-list idea is not supported.**
- For scale: herbal 1.55, recipe pages 1.48, Apicius (real recipes, same entry size) 1.34. The bath text clusters its
  words a little *less* than the other sections and than real recipes, but still more than a list would.
