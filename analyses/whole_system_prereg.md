# Pre-registration: do the pictures and the text form one system across the whole book?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's)

No single feature is picked. If text and pictures are one system, then **as a whole** pages that look alike
should read alike, throughout the book. And if colour carries meaning, some words should go with colours.

## Pages and measurements

Every page with a whole-page image in the Yale list (project author's PDF) and at least 20 words of text in
ZL3b (any locus). Picture = the 14 features of `image_text_open_prereg.md` (same paint detector), each
standardised. Text = (a) the 20 text features of that file, standardised; (b) the page's vocabulary (word
counts). Section (`$I`), dialect (`$L`) and scribe (`$H`) from the ZL3b page headers.

## Known confound, handled in the design

Sections look and read differently (a bath page looks unlike a herbal page and has its own words), and dialect
and scribe go with spelling. That is known and is not "one system". So every shuffle below moves pictures **only
among pages of the same section, dialect and scribe**. A pass means pictures and text go together beyond those.

## Tests (10,000 stratified shuffles, seed 20261217; Holm over 3; pass if corrected p < 0.01)

1. **Look-alike pages read alike (features).** Correlation between picture distances and text-feature distances
   over all page pairs (Mantel). One-sided, positive.
2. **Look-alike pages read alike (vocabulary).** Same, with text distance = 1 − cosine similarity of word counts.
3. **Colour words (herbal pages).** For every word on at least 5 herbal pages (and missing from at least 5), and
   each colour share (red, brown/yellow, green, blue, purple): Mann–Whitney test, pages with vs without the word.
   Statistic = number of word–colour pairs with p < 0.01. Null = the same count after stratified shuffles
   (1,000 for this test). The words that stand out are listed either way.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/whole_system_test.py`; report `output/whole_system_report.md`).
175 pages in 16 section/dialect/scribe strata; 119 herbal pages; 329 words tested for colour.
- Test 1 (features): r = +0.079 vs −0.010 by chance; p = 0.027, Holm 0.053. Not supported.
- Test 2 (vocabulary): r = +0.084 vs −0.009; p = 0.0038, **Holm 0.011 — misses the 0.01 bar by a hair.**
  Not supported by the rule. Both whole-book tests lean the same way: within the same section, dialect and
  scribe, pages that look more alike tend to use more alike words, weakly.
- Test 3 (colour words): 11 word–colour pairs at p < 0.01 vs 13.3 by chance; p = 0.71. **No colour words.**
  The 11 are what chance produces and are listed in the report only as description.
- Worth a fresh, pre-registered check: test 2 on new measurements (e.g. a different picture description), not a
  rerun of this one.
