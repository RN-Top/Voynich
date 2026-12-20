# Do heavy (dark) strokes set the star-linked plant pages apart? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea (Erin, after Fontana)
In Giovanni Fontana's cipher drawings, the strokes that matter are drawn heavy and dark, and the background is drawn
light. If the Voynich plants did the same, the pages whose opening words are linked to star labels (the plant–star
result) might be drawn with more heavy strokes than other plant pages.

Known from the literature before running: J. Stolfi has argued that many Voynich outlines were **retouched later** with a
darker ink, with the faint original strokes showing here and there. So dark strokes may mark later retouching rather
than meaning. Reported with the result either way.

## Measure (fixed now)
Herbal single-page images from the uploaded PDF, scaled to 1,000 px tall. Ink pixels = not painted (Lab chroma ≤ 12 from
the page's median colour) and darker than the page's parchment by a margin (Lab L < 0.6 × median L). Heavy share =
ink pixels with L < 0.35 × median L, divided by all ink pixels. This counts text and drawing ink alike (a stated limit).

## Test
Star-linked pages: the 12 single-page herbal pages among the 14 matched pages (f3v, f6v, f9r, f13v, f16r, f19v, f23r, f27v,
f30v, f37r, f52r, f56r; f90r1 and f90v1 are fold-outs and left out).
Statistic: mean heavy share of star-linked pages minus mean of other herbal pages.
Null: 10,000 shuffles of the star-linked label among herbal pages **of the same Currier language** (seed 20261219).
**Two-sided** (no direction assumed). **Supported if p < 0.05.**

---

## Results (added after the run, 2026-12-19)
Script: `analyses/heavy_strokes_test.py`. Report: `output/heavy_strokes_report.md`.

Heavy share: star-linked pages 0.549, other herbal pages 0.505; two-sided p = 0.40. **Decision: not supported.**
Pages vary a lot (0.33 to 0.85), probably from photography, ink fading and later retouching (Stolfi), which this
whole-page measure can't separate. A sharper version would trace each drawing's own strokes, by eye or in multispectral images.
