# Pre-registration: fingerprint comparison, round 2 — more languages

Committed 2026-12-16, **before** round 2 is run. Amend only below the line at the end.

Round 1 (`fingerprint_prereg.md`) found no close match among Latin and Italian texts. Its stated limit was the
missing languages. Round 2 is **the same method, unchanged** (same Voynich halves, fingerprint, 11 methods,
3 generators, 4,000-word windows, seed 20261216, threshold = 95th percentile of within-text distances, nearest
on half A confirmed if in the top 3 for half B), with ten more base texts added (see `Data/reference/SOURCES.md`):
modern German, modern Czech, modern Hebrew, Biblical Hebrew (consonants only), modern Arabic, medieval Latin
(Aquinas), Old French, Old East Slavic, Sahidic Coptic and Ancient Greek, each also run through the 11 methods.

"Vowels" for the vowel-based methods: Latin-script a e i o u y; Greek α ε η ι ο υ ω; Cyrillic а е и о у ы ѣ ѧ ѫ
ꙗ і ї ѹ ѡ ъ ь ю я; Coptic ⲁ ⲉ ⲏ ⲓ ⲟ ⲩ ⲱ; Hebrew א ו י (the letters used for vowels); Arabic ا و ي ى.

**Decision** as in round 1, plus: report the nearest *plain* language separately. Because the threshold
depends on the whole library, it is recomputed over the larger library; the round 1 threshold is reported too.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/fingerprint2_test.py`; report `output/fingerprint2_report.md`). 157 candidates.
- Nearest to half A: Ancient Greek with vowels dropped, 3.54; also nearest to half B (3.45). **Confirmed: yes.
  Close match: no** — threshold 2.18 (recomputed; round 1 was 2.21). Nothing in the library is a match.
- Next nearest: modern Hebrew written as syllables (3.60), Czech with vowels dropped (3.66), Arabic with
  letters sorted (3.92). The top 10 are mostly abbreviated or consonant-skeleton forms; no single language
  stands out.
- Nearest plain language: modern Czech, 4.62, then Italian 4.76 and Arabic 4.79. All plain languages are
  4.6–5.7 away. Adding Hebrew, Arabic, German, Czech, Greek, Coptic, Old French and Old East Slavic did not
  produce a match.
- Still unmatched by anything: sign predictability (Voynich h2 2.2; plain languages 3.1–3.65; only the verbose
  ciphers go lower, and they are far off on other features) and same-word repeats (0.9%; highest in the
  library 0.75%).
