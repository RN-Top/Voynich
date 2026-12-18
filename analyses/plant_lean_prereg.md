# Pre-registration: does a plant's lean go with its page's text? (the quadrant idea)

Committed 2026-12-17, **before** any plant's lean is coded or compared with text. Amend only below the line.

## Idea (the project author's)

Read medieval-style, a drawing's angle could carry information, as a quadrant turns an angle into an hour. The open
picture test (`image_text_open_prereg.md`) found a near-miss: pages whose painting is heavier on one side had fewer
words ending in -dy (Holm p = 0.027). That measure weighed paint, not the plant's lean, and -dy is far commoner in
Currier B, so it may only reflect two scribes.

## Why the lean is coded by eye

An automatic measure (root centre → top centre) was tried on 8 pages before this file was written and failed: it
followed the page layout and the root's spread, not the stem (f6v, an upright plant, scored 15°). So the lean is
coded by eye, **blind to the text**: from images only, showing the page name and the drawing, before any text count
is made. Codes: **upright**, **leans left**, **leans right** (main stem or the plant as a whole visibly off vertical,
about 10° or more), **can't tell** (several plants, sprawling, fold-out panels cut off). The codes are committed to
`output/plant_lean_codes.csv` before the text is counted.

## Tests (herbal pages, paragraph text, at least 20 words; 10,000 shuffles, seed 20261218; Holm over 2;
## pass if corrected p < 0.01)

1. **Leaning plants and -dy (within scribe).** Share of words ending in -dy, leaning (left or right) vs upright pages.
   Predicted direction: fewer -dy on leaning pages. The lean codes are shuffled only among pages of the same
   dialect and scribe (`$L`, `$H`), so two scribes cannot make the result.
2. **Left vs right.** Same, leans-left vs leans-right pages (two-sided): does the direction matter, as a clock hand
   would?

## What this test cannot do, stated in advance

Turning a lean into a medieval hour, and an hour into a planet, needs the day of the week (each day's hours start
from a different planet) and the season and latitude (the sun's height at a given hour changes with both). None is
known for a drawing, so no planet is assigned here. If test 2 shows direction matters, a narrower, separately
planned test of the hour reading would follow.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/plant_lean_test.py`; report `output/plant_lean_report.md`).
- Coding (blind to text): 112 of 119 herbal plants are drawn upright; only 4 lean visibly (f17v and f56v left, f42r
  and f87r right); 3 can't tell. **The herbal artist almost always drew plants upright**, so lean carries very
  little that could encode anything.
- 1 Fewer -dy on leaning plants: 0.045 vs 0.113 upright, p = 0.21 (Holm 0.23). Not supported.
- 2 Left vs right: p = 0.11 (Holm 0.23). Not supported.
- With 4 leaning pages, both tests have almost no power. The earlier "lopsided" lead came from where the paint sits
  on the page (layout, roots, leaves), not from leaning plants.
