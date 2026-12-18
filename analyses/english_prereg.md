# Pre-registration: Old English charms and Middle English against the Voynich

Committed 2026-12-17, **before** these comparisons are run. Amend only below the line at the end.

## Texts (see `Data/reference/SOURCES.md`)

- **Old English Metrical Charms** (12 Anglo-Saxon healing and protection charms, ~2,700 words) — the first real
  collection of medieval charms in this project (`chant_prereg.md` had only psalms and hymns).
- **Middle English** (the Voynich's own century): Lanfrank's *Science of Cirurgie* (a medical text, c. 1400) and
  *Mandeville's Travels*.

## Test 1: fingerprint (Middle English)

Lanfrank and Mandeville, each through the 11 methods of `fingerprint_prereg.md`, added to the 157-text library of
`fingerprint2_prereg.md`; same measure and threshold rule. **Match** if any Middle English candidate is within the
recomputed threshold of both Voynich halves. (The charms are too short for 4,000-word windows.)

## Test 2: charms (Old English)

The three measures of `chant_prereg.md` on the charms, cut into lines as the manuscript gives them. **Charm-like
echoes** if the charms reach the Voynich bath pages' level on back-to-back repeats (11.8 per 1,000 pairs) **and** on
back-to-back near-repeats (35.2 per 1,000). Otherwise real charms do not echo the way the Voynich does.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/english_test.py`; report `output/english_report.md`).
- Test 1: **no match** (threshold 2.01; nearest 3.13). But Middle English **Lanfrank's surgery (c. 1400)** takes ranks
  1, 2 and 3 of 179 (letters sorted 3.13, plain 3.32, truncated 3.35). Plain Lanfrank is the nearest *plain* language
  in any round so far (next: Czech 4.50, Italian 4.57). Mandeville, also Middle English, is far off (plain 4.90, rank
  58), so it is not "English" that comes close but this medical text. Measured after the run, descriptively: Lanfrank
  is closer mainly because it repeats words and near-variants more than other texts (exact repeats 0.5%, near
  repeats 1.5%, against 0.1% and 0.9% for Mandeville); its letter predictability is still far from the Voynich's
  (h2 3.22 vs 2.21).
- Test 2: Old English charms: back-to-back repeats 2.6 per 1,000 (Voynich bath 11.8), near-repeats 11.1 per 1,000
  (Voynich 35.2), within-line clustering 2.87× (Voynich 1.58×). **Charm-like echoes: no.** Real charms cluster words
  inside lines strongly, but do not echo neighbouring words the way the Voynich does.
