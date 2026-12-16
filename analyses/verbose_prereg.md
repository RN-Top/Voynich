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
