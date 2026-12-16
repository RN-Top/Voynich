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
