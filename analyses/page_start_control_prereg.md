# Is the one-off head word special to plant pages? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Why
The name-lead test found that the first word on each herbal page is a near one-off (37.5% recur elsewhere vs 60.8%
for matched later openers). Two readings: (a) it is the plant's **name**; (b) the scribe writes something special at
the **start of every page or entry**, whatever the subject. This test separates them.

## Test
Exactly the name-lead test 1 method, applied to every **non-herbal** page that has at least two paragraphs
(sections B, S, C, Z, P, T: everything except H). Page-first word = first word of the page's first paragraph.
Later openers = first words of the other paragraphs on the same pages. Measure = share that occur anywhere in the
book outside their own page. Null = for each page-first word, a later opener from non-herbal pages of the same
Currier language and same length in signs (10,000 draws, seed 20261218). One-sided: page-first words recur less.

## Decision (fixed now, both ways)
- **p < 0.05:** non-plant pages show the same habit → reading (b), a page-start habit, gains; the name reading weakens.
- **p ≥ 0.05:** the habit is not general → the one-off head word is special to plant pages, which favours the name reading.
Reported for description: the same numbers section by section.

---

## Results (added after the run, 2026-12-18)
Script: `analyses/page_start_control_test.py`. Report: `output/page_start_control_report.md`.

Non-herbal page-first words recur 0.458 vs 0.484 for matched later openers, p = 0.36.
**Decision: not general, which favours the name reading.** The strong one-off effect (0.375 vs 0.608) is found on
plant pages, not across the book.

Cautions, no decision: (1) fewer pages here (72 vs 120), so a smaller effect could be missed; (2) by section, the
bath pages (B, 19 pages: 0.37 vs 0.57) and the text-only pages (T, 6 pages) lean the same way as the plant pages,
while pharmacy (P) and astronomical (C) pages go the other way. The bath pages are worth a look of their own.
