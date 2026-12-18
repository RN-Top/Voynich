# Pre-registration: are the zodiac figures numbered degrees? (the astrolabe idea)

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (the project author's medieval lens)

On an astrolabe each zodiac sign is a 30° arc. The Voynich zodiac wheels carry about 30 labelled figures per sign
(ZL3b Lz labels, counted before this file: 30 on Pisces, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius; 29 on
Gemini; 15 + 15 on the two Aries and the two Taurus pages). If each figure is a degree and its label names or numbers
that degree, then the label at a given position should resemble the label at the same position in other signs.

## Data

The 7 signs with 30 labels on one page, labels in ZL3b order (the transcribers' order around the rings). Because the
start point of each ring is not known, each pair of signs is compared at the best of the 30 rotations.

## Statistic

For each of the 21 pairs of signs: the largest number, over the 30 rotations, of positions whose two labels share an
unusual chunk (rare chunk as in `plant_star_prereg.md`) or are identical. S = the sum over the 21 pairs.

## Null

Shuffle the label order within each sign (1,000 shuffles, seed 20261218) and recompute S with the same best-rotation
rule, so taking the best rotation is built into the null. Pass: p < 0.01.

## Caution

ZL3b's order runs ring by ring (outer, then inner), so a single rotation is only an approximation of position on the
wheel. A pass would say labels repeat by position; a fail does not rule out degree numbering written some other way.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/zodiac_degrees_test.py`; report `output/zodiac_degrees_report.md`).
- The count itself fits degrees: 30 labelled figures per sign (Gemini 29; Aries and Taurus 15 + 15 over two pages).
- But the labels do not repeat by position: S = 19 vs 17.9 shuffled (max 22), p = 0.24. **Not supported.** Only 37
  of 18,900 cross-sign label pairs share a rare chunk or are identical at all, so the labels are nearly all
  different words: they are not a shared set of degree numbers or degree names, at least not in ZL3b's ring order.
