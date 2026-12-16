# Pre-registration: do plant-page opening words share unusual spellings with the Rosettes labels?

Committed 2026-12-16, **before** the test below is run. Amend only below the line at the end.

## Idea

The plant-star test (`plant_star_prereg.md`) found that herbal opening words share unusual spellings with
the star labels far more than with other labels. There, the labels of the Rosettes fold-out (folio `fRos`
in ZL3b) were only part of the comparison pool. This test makes the Rosettes labels the target, using the
same method, to see whether that page also links to the plant pages.

## Data (ZL3b, commit as on main)

- **Opening words:** the first word of the first paragraph line of every Herbal-section page (as before).
- **Rosettes labels:** every word of the label loci (code L0) on folio `fRos`.
- **Comparison labels:** every word of all other label loci (codes L0, La, Lc, Lf, Ln, Lp, Lt, Lx, Lz),
  **excluding** `fRos` and excluding the star labels (Ls), which are already known to be linked.
- Word reading, rare-symbol handling and word splitting exactly as in `plant_star_test.py`.

## Unusual spelling

A three-letter chunk, with word start and end marked, occurring in fewer than 20 different word types in
the whole transcription (unchanged).

## Statistic

S = number of opening words that share at least one unusual chunk with at least one Rosettes label word.

## Null

Draw the same number of label words as there are Rosettes label words, at random from the comparison labels
(10,000 draws, seed 20261216), and count S for each draw. Pass: p < 0.01. One test, no other variants.

## Decision

**Supported** if it passes; matches are then listed as leads. **Not supported** otherwise. Matches are
listed either way, as description only.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/rosettes_test.py`; report `output/rosettes_report.md`). 116 herbal opening
words; 157 Rosettes label words; 956 comparison label words. S = 11 vs 6.9 expected, p = 0.052.
**Not supported** (threshold p < 0.01). For scale: with 157 words (vs 86 star labels) the Rosettes page gets
about 7 matches by chance alone; it lands a little above that, while the star labels stand at 13 vs 4.4
(p = 0.0002) under the same method. Several of the 11 matches rest on common-looking short chunks
(`ny$`, `oo$`, `dey`), and 2 of them share the same Rosettes word (`opdady`).
