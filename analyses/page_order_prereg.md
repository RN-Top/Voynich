# Pre-registration: does the text flow from page to page in the current order?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's)

The leaves were rebound, possibly out of order. If the text was written in sequence, pages that were next to each
other should share more vocabulary than other pages. Two kinds of neighbours behave differently:
- **Same leaf** (front → back of one leaf, e.g. f3r → f3v): these can never have been separated by rebinding,
  so they show what true neighbours look like.
- **Next leaf** (back of one leaf → front of the next in today's order, e.g. f3v → f4r): these may have been
  moved apart or brought together by the rebinding.

## Data

ZL3b, all text (any locus), words as in `plant_star_test.py`; pages with at least 30 words; pages in file order;
a leaf = the folio number (fold-out panels f67r1, f67r2 … belong to leaf 67). Similarity of two pages = cosine of
their word counts.

## Known confound

Neighbouring pages usually share section, dialect and scribe, which alone makes them alike. So pairs are only
compared with pairs **of the same section, dialect and scribe** (ZL3b `$I`, `$L`, `$H`): only neighbour pairs whose
two pages share all three are used, and the null shuffles pages only within those groups.

## Tests (10,000 shuffles, seed 20261218; Holm over 2; pass if corrected p < 0.01, one-sided)

1. **Same-leaf neighbours** are more alike than shuffled pairs from the same group.
2. **Next-leaf neighbours** are more alike than shuffled pairs from the same group.

## Reading the result

- 1 passes, 2 passes: the text flows across leaves in today's order too, at least in part.
- 1 passes, 2 fails: neighbours share words, but today's leaf order breaks that, which fits a rebinding out of order
  (or leaves written as separate units).
- 1 fails: neighbouring pages are not more alike than others; page order cannot be rebuilt from vocabulary.
Next-leaf junctions are listed from least to most alike, as candidates for moved leaves.
Caveat stated in advance: same-leaf pages may be alike because they were written in one sitting, not because the
text runs on.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/page_order_test.py`; report `output/page_order_report.md`). 224 pages; 90
same-leaf and 61 next-leaf pairs inside one section/dialect/scribe.
- 1 Same leaf: 0.422 vs 0.348 shuffled; p = 0.0001 (Holm 0.0002). **Supported.**
- 2 Next leaf: 0.392 vs 0.359 shuffled; p = 0.0012 (Holm 0.0012). **Supported.**
- Reading (as set out above): neighbouring pages share vocabulary, and this carries across leaves in today's order,
  at about half the strength it has within a leaf (+0.033 vs +0.074). That fits text written in sequence with some
  leaves out of place, or leaves written in batches; it does not by itself show which.
- Weakest next-leaf junctions (candidates for moved leaves), similarity vs group mean: f24v→f25r 0.035 vs 0.281;
  f67v1→f68r1 0.043 vs 0.132; f52v→f53r 0.106 vs 0.281; f70v1→f71r 0.149 vs 0.239; f27v→f28r 0.171 vs 0.281.
  Descriptive only; checking them against physical evidence (quire structure, ink offsets) is the next step.
