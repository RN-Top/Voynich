# Pre-registration: fingerprint round 3 — is the Voynich closest to a (ciphered) pharmacy text?

Committed 2026-12-16, **before** round 3 is run. Amend only below the line at the end.

## Idea (the project author's)

The Voynich may be pharmacy language — recipe text, ingredient lists, apothecaries' abbreviations — put into a
cipher. Round 2 compared general texts only. Round 3 adds real Latin pharmacy and recipe text and a
scribal-abbreviation method, keeping everything else the same.

## Added to the round 2 library (round 2 kept unchanged, same seed and order)

- Base texts: Celsus *De medicina* 5–6 (compound medicines), Pliny *Natural History* 20–27 (plant remedies),
  Apicius (recipes). Each through the same 11 methods.
- Method 12, **scribal abbreviation**, applied to these three and, for a fair comparison, to the other Latin
  texts (Bede, Caesar, Isidore, Aquinas): endings -orum -ibus -us -um -is -em -am -ae → one ending sign each;
  word-initial per-/pro-/prae-/con- → one sign each; et → one sign; m or n after a vowel and before a consonant →
  one nasal mark; then the vowel-dropping and truncation methods are not stacked on top.

## Decision

- **Pharmacy closer:** the nearest candidate to half A is a pharmacy/recipe candidate (Celsus, Pliny or
  Apicius, any method) **and** it is among the 3 nearest to half B.
- **Match:** additionally within the threshold (95th percentile of within-text distances, recomputed).
- Also reported: the nearest pharmacy candidate's rank and distance, and the nearest non-pharmacy candidate.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/fingerprint3_test.py`; report `output/fingerprint3_report.md`). 197 candidates.
- Nearest overall is still Ancient Greek with vowels dropped (3.43; half B 3.35). Threshold 2.52.
  **Pharmacy closer: no. Match: no.**
- Nearest pharmacy/recipe candidate: Apicius with vowels dropped, rank 18 (4.45). Celsus 5–6 (the real
  compound-medicine text) does no better: best rank 28 (letters sorted, 4.58); plain Celsus is rank 68.
- Scribal abbreviation moved texts *away* from the Voynich (Celsus 5.03 plain → 5.65 abbreviated).
- Descriptive only: among plain texts, Apicius (recipes) is the nearest Latin text and second overall after
  modern Czech; the gap is small (4.57 vs Italian 4.69 in the full report's scaling).
- Limit: no *Antidotarium Nicolai* text was reachable; Celsus 5–6 stands in for Latin pharmacy text.
