# Pre-registration: Voynich-shaped verbose ciphers

Committed 2026-12-16, **before** anything below is built or run. Amend only below the line at the end.

## Idea

Rounds 1–3 of the fingerprint comparison (`fingerprint*_prereg.md`) showed the Voynich is far more predictable
(h2 ≈ 2.2) than any language (3.1–3.65), and that the only method pushing text that way was a verbose cipher
(each letter written as a group of signs). Those verbose ciphers used invented signs and were far off on other
features. Here the cipher groups are the Voynich's own recurring sign groups, placed the way the Voynich places
them, to see whether a language put through such a cipher lands close.

## Sign groups (built from Voynich half A only)

Each half-A word is cut, longest match first, into groups from this fixed list: qo cth ckh cph cfh ch sh eee ee
aiiin aiin ain aiir air iin ir ar al am or ol dy ey d k t p f l r s y o a e m n i q c h g x v, and any rare sign
alone. Groups are ranked by frequency: overall, and separately at word start, middle and end.

## Ciphers (each plaintext letter, ranked by its frequency in that text, gets the group of the same rank;
## if there are more letters than groups, ranks wrap around)

- **A, verbose:** every letter → overall group of its rank.
- **B, positional verbose:** first letter of a word → start group of its rank; last letter → end group; others →
  middle group. Fully decodable, like a slot system.
- **C, positional verbose after vowels dropped** (vowel sets as in round 2).
Output is written in Voynich signs (ch, sh etc. one sign each) so it is measured exactly like the Voynich.

## Plaintexts

Latin Bede, Latin Caesar, Latin Aquinas, Celsus 5–6, Italian Dante, German, Czech, Biblical Hebrew, Arabic,
Ancient Greek. **Control** for each: random letters drawn with that text's letter frequencies and word lengths
(no language), put through cipher B.

## Comparison

Fingerprint, windows, distance and threshold (95th percentile of within-text distances) exactly as in round 3,
recomputed over the round 3 library plus these candidates.

## Decision (pick on half A, judge on half B)

1. The verbose candidate nearest to half A is chosen.
2. **Supported** if, on half B, it is within the threshold **and** nearer than its own no-language control.
3. Otherwise **not supported**. Distances and ranks of all verbose candidates are reported either way.
Note: using the Voynich's own groups builds some resemblance in by design; the no-language control is there to
separate what the cipher contributes from what the language contributes.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/verbose_test.py`; report `output/verbose_report.md`). 237 candidates.
- Chosen on half A: cipher C (positional verbose after vowels dropped) on **modern Czech**, 2.54, rank 1 of 237.
- Half B: 2.43, rank 1, **within the threshold (2.51)**; its no-language control is 5.76.
  **By the pre-registered rule: SUPPORTED.** This is the first candidate in any round to fall inside the
  threshold.
- Second: the same cipher on Ancient Greek, 3.12 (outside). Cipher C beat ciphers A and B for every language.
- Cautions, stated here so they travel with the result:
  1. It passes narrowly (A 2.54 is just above the threshold; B 2.43 just below).
  2. The two Voynich halves are very alike (0.15 apart), so half B is a weak independent check.
  3. The sign groups come from the Voynich itself, so part of the resemblance is built in; the controls show
     the language adds a lot (5.76 → 2.43), but not which language: only one Czech text (modern fiction,
     diacritics stripped) was tried, and ten languages were compared, so one winning is expected to happen
     somewhere.
  4. Still unmatched: word-length spread (2.47 vs 1.62), sign predictability (2.56 vs 2.2), same-word repeats
     (0.5% vs 0.9%).
- What it does support: "a language with vowels dropped, spelled with the Voynich's own sign groups placed by
  position in the word" is the first kind of system tested that comes this close. It does **not** show the
  Voynich is Czech, and it decodes nothing.
- Needed next, pre-registered: other Czech texts (especially Old Czech), a fresh set of languages, and the
  cipher's groups built from half B and judged on half A.
