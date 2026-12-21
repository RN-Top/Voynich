# Is red paint concentrated on the pages with women? (pre-registration)

Date: 2026-12-20. Written and committed before the test is run.

## Idea
A video creator (as summarised to Erin) says the "female" pages are where red ink shows up, tied to the blood humour.
Testable form: pages with women drawn on them (bath section B and zodiac section Z) carry more red paint than other
illustrated pages.

## Data
Single-page images from the uploaded PDF (fold-out images left out), scaled to 1,000 px tall.
Red pixel = HSV hue < 15° or > 345°, saturation ≥ 0.35, value ≥ 0.25. Red share = red pixels / all pixels.
Women pages = section B or Z (ZL3b `$I`). Other pages = every other section with an image.

## Test
Statistic = mean red share of women pages minus mean red share of other pages.
Null: 10,000 shuffles of the women/other label among pages (seed 20261220). One-sided (women pages redder).
**Supported if p < 0.05.**

## Limit stated now
Section style (e.g. tubs, backgrounds) could drive red share regardless of the women, so a pass would show "the
women sections use more red", not that red means female.

---

## Run recorded as invalid (2026-12-20)
Ran once (`output/red_women_report.md`, women pages 0.0001 vs others 0.0023, p 1.00), but the result does not count:
(1) the red detector failed a check made right after: the red stars on f103r have saturation about 0.24–0.49, mostly
below the 0.35 cut, so the recipe pages scored zero red; (2) Erin then clarified that the creator's "female" pages are
**plant pages** with red ink, not the bath/zodiac pages. A new, separate plan follows for the plant pages.
