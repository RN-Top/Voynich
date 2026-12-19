# Do plants that share a star word look alike? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Idea
The plant–star result links herbal opening words to star labels (`output/plant_star_report_original.md`).
If a shared star word really ties plants to one star, plants sharing it may be drawn alike
(same colours, same root style, same layout). Picture → word → star.

## Groups (from the existing match table, fixed now)
**Test 1, same star label:**
- `okoaly`: f3v, f6v, f13v
- `opocphor`: f16r, f19v, f27v
- `o@167olchc@133hy`: f30v, f56r

**Test 2, same star page:**
- f68r1: f3v, f6v, f9r, f13v, f37r, f52r
- f68r2: f16r, f19v, f23r, f27v, f30v, f56r

## Picture measure
The same 30 picture numbers as the picture-twins test (14 features from `image_text_open_test`, paint coverage
in a 4×4 grid, 8-bin hue histogram), standardised across all herbal single-page images; Euclidean distance.

## Test
Statistic = mean picture distance between pages in the same group (all within-group pairs).
Null: 10,000 draws (seed 20261218); each group page is replaced by a random herbal page of the **same Currier
language**, no page used twice in a draw. One-sided p = share of draws with a mean distance as small or smaller.
Tests 1 and 2 Holm-corrected together. **Supported if Holm p < 0.05.**

## Also reported (no decision)
Each group's mean distance and which picture numbers its pages share most.
