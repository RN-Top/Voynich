# Picture twins across the whole book (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Idea (open-ended)
Let the pictures speak for themselves: for every page, find the page anywhere in the book whose
picture looks most like it (its "picture twin"). Then ask whether picture twins also share words.
If pictures and text are one system, pages that look alike should share vocabulary more than
chance, even after allowing for section and dialect.

## Data
- Every single-page image in the uploaded full PDF (Yale image n = PDF page n+1), mapped to folios with
  `Data/yale_ms408_images.csv`. Fold-out images (several panels in one image) are left out.
- Pages need at least 30 words of text (ZL3b, all text loci).

## Picture description (fixed now)
The 14 picture features from `image_text_open_test.img_features` (paint colours, coverage, position, size,
root share, blob counts, left-right balance, detail), plus paint coverage in a 4×4 grid (16 numbers) and an
8-bin hue histogram of painted pixels. Each number is standardised across pages; distance is Euclidean.

## Picture twin
A page's twin = the page with the smallest picture distance, not on the same leaf and not on the leaves
just before or after (folio number ±1), so that ink showing through or a facing page can't make a twin.

## Test
Word overlap of two pages = shared word types / all word types (Jaccard).
Observed = mean overlap of each page with its twin.
Null (2,000 draws, seed 20261218): each twin is replaced by a random page of the **same section and same
Currier language as the twin**, also not within ±1 leaf. One-sided p. **Supported if p < 0.05.**

## Also reported (leads only, no decision)
The 15 closest twin pairs, their sections, and their word overlap; and how many twins cross sections.

---

## Results (added after the run, 2026-12-18)
Script: `analyses/picture_twins_test.py`. Report: `output/picture_twins_report.md`. 175 pages.

Word overlap with picture twin 0.0896 vs chance 0.0871, p = 0.0505. **Decision: not supported** (just missed).

Notes, no decision: the closest twins are all recipe pages (section S), which are nearly all text with small stars,
so they look alike for a dull reason. 26 of 175 twins cross sections; the closest cross-section twins are
f4r (herbal) ↔ f73v (zodiac) and f41r (herbal) ↔ f75r (bath). This is the third near miss linking pictures and
words across the book (whole-system Holm 0.011, near-twin test 3 p 0.051, this p 0.0505): each alone fails the rule,
and together they hint at a weak link that the picture measures are too crude to show.
