# Pre-registration: do the parts of a Voynich word depend on each other?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea

Voynich words seem built from a beginning, a middle and an end. In a real language (plain or simply enciphered)
those parts depend on each other: endings go with particular stems. If words were assembled by picking parts from
a table (the "table and grille" idea), the parts would be close to independent. Measuring how much the beginning
of a word tells you about its end separates the two. A letter-for-letter cipher does not change this measure.

## Measure

- Word **types** (distinct words) of 4 or more signs. Voynich signs counted as in `fingerprint_prereg.md`
  (ch, sh, cth, ckh, cph, cfh and each `@nnn;` = one sign); other texts by letter.
- **Beginning** = first 2 signs, **end** = last 2 signs.
- Mutual information I(beginning; end). Its chance level is removed by shuffling the ends among types of the same
  length (200 shuffles); **excess dependence** = (I − mean shuffled I) / min(H(beginning), H(end)).
- To keep sizes equal: 3,000 types drawn at random, 20 times, averaged (seed 20261217).

## Texts

- **Voynich**, half A and half B (as in `fingerprint_prereg.md`), measured separately.
- **Every plain-language text in `Data/reference/`** (Latin, Italian, Old Czech, German, Czech, Hebrew, Arabic,
  Greek, Coptic, Old French, Old East Slavic and the 17 later UD languages) with at least 3,000 such types.
- **Table generators** (no language): (a) the Voynich's own parts — every Voynich type of 4+ signs is cut the same
  way and new words are made by drawing a beginning, a middle and an end independently, keeping the length mix;
  (b) the self-citation generator of `fingerprint_prereg.md`.

## Decision (must hold on both halves)

- **Language-like:** the Voynich's excess dependence is at least as high as the lowest plain language's.
- **Table-like:** it is no higher than the highest of 20 runs of generator (a).
- **In between:** anything else (dependence present but weaker than in any language tested).
The full ranking is reported.

---
Amendments (dated, below this line only):
