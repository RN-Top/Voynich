# Pre-registration: is the f57v ring order a musical scale?

Written 2026-12-26, before any run of this test.

## Idea

A fan-made "Voynich songbook" plays the text as music, using the order of the f57v ring
(o l d r v x k m f 1 t 2 3 4 y c 5) as a scale from low to high. If the ring really is a scale
(or any ordered sign list that writers followed), then reading words with that order should give
**smoother tunes** — smaller jumps from note to note — than reading them with a random order of the same signs.

## Data and rules (fixed now)

- Text: `Data/Zl3b-n.txt`, paragraph and label lines, parsed with `plant_star_test.words_of`.
- f57v is left out (the key comes from it).
- Only the ring letters that are EVA letters are used: **o l d r v x k m f t y c**.
  Their ranks follow the ring: o=0, l=1, d=2, r=3, v=4, x=5, k=6, m=7, f=8, t=9, y=10, c=11.
  The digit signs of the ring are not EVA letters and are dropped.
- Every other letter (e, a, i, n, h, s, q, p, g ...) is skipped. No hand-assigned notes.
- Within each word, take the ring letters in order. Each pair of neighbours is one step.
  Step size = |rank difference|. Steps never cross a word gap.
- **Statistic:** mean step size over all steps. Smaller = smoother.
- **Null:** 10,000 random orders of the 12 ranks (seed 20261226), same text. p = share of
  random orders with mean step ≤ the ring's (one-sided, plus one in numerator and denominator).
- **Currier A and Currier B are tested separately** (pages by `$L`). Pages with no `$L` are not used.
  Holm correction over the 2 tests.

## Outcomes

- **Supported:** Holm p < 0.05 in both A and B.
- **Partly:** Holm p < 0.05 in only one.
- **Not supported:** neither.

Also reported (description only, no test): where the ring order ranks among all random orders,
and the result for the reversed ring (same by design, as a check of the code).

## Limits

Smoothness can come from any sign order that puts letters that often sit together next to each other.
A pass would show the ring order matches how letters follow each other in words; it would not prove
the text is music.

---
## Results

**2026-12-26, results** (`analyses/ring_scale_test.py`; report `output/ring_scale_report.md`).

| | Currier A | Currier B |
|---|---|---|
| Steps counted | 21,231 | 42,164 |
| Ring order, mean step | 4.98 | 5.34 |
| Random orders, mean step | 4.27 | 4.23 |
| p (ring smoother than random) | 0.83 | 0.94 |
| Holm | 1.00 | 1.00 |

**Not supported.** The ring order gives *bigger* jumps than a typical random order in both A and B,
so it does not act like a scale that follows how letters sit together in words. The reversed ring
gives the same numbers, as it should.
