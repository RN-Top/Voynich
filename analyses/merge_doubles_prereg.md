# Pre-registration: if side-by-side near-copies are merged into one word, does the text look more like a language?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's)

The Voynich puts near-identical words side by side ("qokedy qokeedy") about 35 times per 1,000 word pairs, against
under 10 in every Latin text tested (`chant_prereg.md`). If each such run is really one word written with an echo,
merging the run into one word should make the rest of the text look more like a real language.

## Merging

- **A:** a word identical to the word before it in the same line is dropped.
- **B:** a word identical to, or one sign different from, the word before it in the same line is dropped (the first
  of the run is kept).

## Measure

The fingerprint of `fingerprint2_prereg.md` (same windows, same 157-text library of languages, ciphers and
generators), **leaving out the two measures that count side-by-side repeats** (exact and near repeats), since
merging removes those by construction. Distance to the nearest *plain language* and to the nearest candidate of any
kind, before and after merging, for Voynich half A and half B.

## Decision

**Closer to language** if, under merge B, the distance to the nearest plain language drops by at least 10% on both
halves. Otherwise not supported. All numbers reported.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/merge_doubles_test.py`; report `output/merge_doubles_report.md`).
- Merge A removes 287 of 35,064 words; merge B removes 1,630 (4.6%).
- Distance to the nearest plain language (Italian, on both halves): half A 1.92 → 1.92, half B 1.96 → 1.96.
  **0% change. Not supported.**
- Merging the near-copies changes nothing else about how the text looks: letter predictability, word lengths and
  vocabulary stay where they were. The side-by-side echoes are a layer on top; removing them does not uncover a more
  language-like text underneath. The distinctive part of the Voynich lies in how its words are built, not in the echoes.
