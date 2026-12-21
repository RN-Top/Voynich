# Do the red-painted plant pages form a group of their own? (pre-registration)

Date: 2026-12-20. Written and committed before the test is run.

## Idea
A video creator (as summarised to Erin) says the plant pages where red ink shows up are "female" pages, a group with
its own meaning (blood humour). If the red pages are a real group, their text should share more vocabulary with each
other than with the other plant pages. Erin's rule: compare A with A and B with B.

## Red detector (checked by eye before this plan)
Image scaled as loaded; red pixel = Lab a* more than 12 above the page's median a*. Checked on f2r (red root found),
f3r (red leaf bands and roots found), f1v (no red, none found). A plant page is **red** if red pixels are ≥ 0.2% of the page.
Herbal (H) single-page images only.

## Test
Pairs of plant pages in the same Currier language. Similarity = Jaccard of word types (ZL3b, all words on the page).
Statistic = mean similarity of red–red pairs minus mean similarity of red–not-red pairs.
Null: 10,000 shuffles of the red label among pages within each language (seed 20261220). One-sided.
**Supported if p < 0.05.**

---

## Results (added after the run, 2026-12-20)
Script: `analyses/red_plants_test.py`. Report: `output/red_plants_report.md`.
118 plant pages, 49 with red paint (A 33, B 16). Word overlap red–red 0.0838 vs red–not-red 0.0836; p = 0.66.
**Decision: not supported.** Red plant pages do not form a vocabulary group; red is used on about 4 in 10 plant pages,
which looks like ordinary decoration (roots, flowers) rather than a marker for a special set of pages.
