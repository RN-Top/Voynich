# Do the bath pages share words with the zodiac labels? (pre-registration)

Date: 2026-12-20. Written and committed before the test is run.

## Idea (Erin, barber-surgeon angle)
Medieval bathhouse keepers did cupping and bloodletting, and days for bathing and bloodletting were set by the stars
(zodiac man, bloodletting calendars). If the Voynich's bath pages are about such treatments, timed by the zodiac, the
bath text should share more vocabulary with the zodiac labels than other Currier B text does.

## Data
ZL3b. Zodiac labels = all label words (locus starting `L`) on zodiac (Z) pages. Bath text = all words on bath (B) pages.
Comparison texts (Currier B, Erin's rule): recipe pages (S) and herbal B pages (H with `$L=B`).

## Measure
Coverage = share of zodiac-label word types that appear in a text sample. Texts differ in size, so each is measured on
random samples of 3,000 words drawn from its pages (100 samples, averaged).

## Tests
1. Bath vs recipes. 2. Bath vs herbal B.
Statistic = bath coverage minus comparison coverage. Null: 2,000 shuffles of which pages belong to which group
(within the pair being compared; seed 20261220), each measured the same way (20 samples per shuffle).
One-sided. Holm-corrected together. **Each supported if Holm p < 0.05.**

---

## Results (added after the run, 2026-12-20)
Script: `analyses/bath_zodiac_test.py`. Report: `output/bath_zodiac_report.md`. 283 zodiac label word types.

Coverage of zodiac labels by 3,000-word samples: bath 0.181, recipes 0.258, herbal B 0.255. Holm p = 1.00 for both.
**Decision: not supported.** The bath text shares *fewer* words with the zodiac labels than the recipe or herbal B text
does. The bath pages have their own narrow vocabulary (see the chant and near-twin tests), which is the likely reason.
