# Pre-registration: does medical writing as a group sit closer to the Voynich?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Why

In `english_prereg.md` Lanfrank's surgery (Middle English, c. 1400) was the nearest plain text to the Voynich in any
round, while Mandeville (same language, travel book) was far. One book proves nothing; the fair question is whether
**medical and practical writing as a group** sits closer than other prose **in the same language and period**.

## Texts (all fresh: none used in any earlier test; see `Data/reference/SOURCES.md`)

Medical/practical (M): Arderne on fistula; *Book of Quinte Essence*; *Secreta secretorum*; two 15th-century cookery
books. Non-medical prose (N): *The Brut*; *Gesta Romanorum*; Wyclif's sermons; *An Alphabet of Tales*.
All plain (no cipher methods). Chaucer's *Treatise on the Astrolabe* is reported alongside, not in either group.

## Measure

Fingerprint distance of `fingerprint2_prereg.md` (11 measures, 4,000-word windows), standardised over the round-2
library plus these texts and the Voynich halves; each text's distance = mean of its distances to half A and half B.

## Decision

Statistic = mean distance of N minus mean distance of M. Exact permutation over the 70 ways to split the 8 texts into
two groups of 4. With 8 texts the smallest possible p is 1/70 = 0.014, so: **supported** only if the observed split is
the most extreme one (every medical text nearer than every non-medical text, p = 0.014). Otherwise not supported.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/medical_group_test.py`; report `output/medical_group_report.md`).
- Medical group slightly nearer on average (non-medical minus medical = +0.25), exact p = 0.20. **Not supported.**
- Two medical texts are nearer than every non-medical one (*Secreta secretorum* 4.34, *Quinte Essence* 4.98), but the
  cookery books (5.26) and Arderne (5.27) sit among the non-medical texts (5.07–5.37).
- Lanfrank (3.40) stays far nearer than any of the eight new texts, medical or not: it is one book that stands out,
  not medical writing as a class. What makes Lanfrank's copy different is not settled; the edition's spelling and
  abbreviation conventions are one possibility.
