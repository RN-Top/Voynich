# Pre-registration: word-part dependence on running text (tokens) — confirming "in between"

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Why

`word_parts_prereg.md` (distinct words) gave a misleading verdict; an exploratory check on running text (word
tokens) put the Voynich at about 0.10, between a random table of its own parts (≈ 0.01) and six languages
(0.16–0.25). That check used the two halves of the book and six languages, so it is **not** repeated as the test.
This test makes new predictions on data the exploratory check did not look at.

## Measure

As in `word_parts_prereg.md` (first 2 vs last 2 signs, words of 4+ signs, excess mutual information over
same-length shuffles, normalised by the smaller entropy), but on **tokens**: 8,000 tokens of 4+ signs drawn at
random with replacement, 10 samples averaged, 200 shuffles each, seed 20261218.

## Predictions (all must hold for "in between" to be confirmed)

The Voynich value is **above the highest of 20 runs of the Voynich-parts table generator** and **below the lowest
of all plain-language texts in `Data/reference/`** (37 texts, 31 never used for this measure), for each of:
1. Currier **A** pages only (ZL3b `$L=A`), all sections;
2. Currier **B** pages only (`$L=B`), all sections;
3. **herbal** pages only;
4. **non-herbal** pages only.
(The dialect and section splits were not looked at in the exploratory check.)

## Descriptive (no decision)

Which systems land in the Voynich's range: Latin (Bede) and Italian (Dante) put through the round-1 methods
(vowels dropped, truncation, syllables as words, verbose 2-sign, letters sorted) and the positional verbose
cipher of `verbose_prereg.md`, and the self-citation generator.

---
Amendments (dated, below this line only):
