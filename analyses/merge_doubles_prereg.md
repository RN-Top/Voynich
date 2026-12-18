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
