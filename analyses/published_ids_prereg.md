# Testing other researchers' plant identifications (pre-registration)

Date: 2026-12-19. Written and committed before the tests are run.

## Idea (Erin)
Take what others have found about the plants and test it. Two published lists are used:
Edith Sherwood's identifications (nearly every herbal page) and Ethel Voynich's / Petersen's older list (~30 pages)
(`Data/reference/published_plant_ids.csv`).

## Honest note
Claude read both lists while collecting them, so it has seen roughly how often they agree. The rules below are applied
by script exactly as written, with no judgement calls, so that seeing the lists cannot steer the result.

## Test 1: do the two lists agree more than chance?
Genus = first word of each name, lower-cased, with these fixed equivalences only: `cyanus`→`centaurea`,
`violaceae`→`viola`, `tamus`→`dioscorea`. Agreement = same genus.
Folios with both lists filled. Statistic = number of agreements.
Null: 10,000 shuffles of the ELV/Petersen names among those folios (seed 20261219). One-sided.
(Caution stated now: Sherwood may have known the older list, so agreement can be copying, not independent confirmation.)

## Test 2: do pages Sherwood calls the same genus start with similar words?
Our name result says each plant page opens with a one-off word, like a plant name. If Sherwood's names were right and the
first word is the name, two pages she gives the same genus should open with more similar words than two random herbal pages.
Pairs = all pairs of herbal pages with the same Sherwood genus (by the rule above).
Similarity of first words = 1 − (edit distance in signs / longer word's length), after dropping a leading gallows sign.
Null: 10,000 random sets of the same number of pairs of herbal pages with Sherwood IDs (seed 20261219). One-sided higher.

Tests 1–2 Holm-corrected together. **Each supported if its Holm p < 0.05.**

---

## Results (added after the run, 2026-12-19)
Script: `analyses/published_ids_test.py`. Report: `output/published_ids_report.md`.

| Test | Observed | Chance | Holm p | Pass |
|---|---|---|---|---|
| 1. Sherwood and ELV/Petersen agree on genus (28 pages) | 5 | 0.31 | 0.0002 | yes |
| 2. Same-genus pages have similar first words (8 pairs) | 0.202 | 0.202 | 0.47 | no |

**Decision: test 1 supported, test 2 not.**
The two lists agree on 5 of 28 pages: f1v belladonna, f2r cornflower/centaury, f9v violet, f17v black bryony, f18r aster.
That is far above chance, but (as stated up front) Sherwood may have known the older list, so it can be copying rather
than two independent confirmations; the other 23 pages disagree. Pages Sherwood gives the same genus do not open with more
similar words. So either her same-genus calls are wrong, or the first words are not plant names, or both; this test can't tell which.
Agreed pages worth keeping as the best-supported names: f1v, f2r, f9v, f17v, f18r.
