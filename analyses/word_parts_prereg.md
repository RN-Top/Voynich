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

**2026-12-17, results** (`analyses/word_parts_test.py`; report `output/word_parts_report.md`).
- Voynich half A −0.021, half B −0.021. Plain languages −0.005 to 0.030. Voynich-parts table generator: 20 runs
  from −0.0099 to −0.0012. **By the rule as written: TABLE-LIKE** (both halves at or below the generator's highest).
- **But the rule misfires here, and this is stated plainly:** the Voynich is not *inside* the generator's range, it
  is far *below* it (−0.021 vs −0.010 at lowest). At the level of distinct words, Voynich beginnings and endings
  *avoid* each other more than independently drawn parts would. Independent parts cannot do that, so the honest
  reading is **not table-like**: the parts are dependent, in an avoiding way the rule did not foresee.
- The measure itself is weak at the level of distinct words: every text sits near zero (picking distinct words
  flattens the counts), so small inventories like the Voynich's are pushed down.

**Exploratory, not pre-registered (run after seeing the above):** the same measure on word *tokens* (8,000 tokens of
4+ signs, 5 samples): Voynich 0.10 on both halves; Voynich-parts generator 0.008; Latin Bede 0.16, Italian 0.22,
Old Czech 0.20, German 0.20, Biblical Hebrew 0.25, Celsus 0.23. On this view the Voynich's parts clearly depend on
each other, at about half the strength of the languages checked: **in between**. This needs its own
pre-registered test before it counts.
