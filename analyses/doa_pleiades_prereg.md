# Pre-registration: are the "doa" herbal pages tied to the Pleiades page?

Erin Rae Toppe. Written 12 December 2026, **before** the test is run. Change only by dated
amendments below the line at the end.

## Background

The seven-star cluster on f68r3, usually read as the Pleiades, carries the label *doaro*. Its only
unusual chunk (fewer than 20 word types) is *doa*. In ZL3b, *doa* occurs in six words: f3v
*cthodoaly*, f13r *doaiin*, f16r *doal* (herbal pages), f68r3 *doaro*, f69v *doair*, f102r2
*doaiin*. This was noticed after looking, so it is a lead, not a result.

## Hypothesis

If *doa* on these three herbal pages points to the Pleiades page, their text should share
**other** unusual spellings with f68r3 more than other herbal pages do.

## Data (ZL3b, read exactly as in the plant–star test)

- **Doa pages:** all words on f3v, f13r, f16r.
- **Target:** all words on f68r3 (labels, rings and radial lines).
- **Unusual chunk:** three-letter chunk (word start and end marked) in fewer than 20 word types.
  The chunk *doa* itself is **excluded** everywhere, so the lead cannot count itself.

## Primary statistic

S = number of distinct unusual chunks found both in the doa pages and on f68r3.

**Null:** draw 3 other herbal (`$I=H`) pages at random (10,000 draws, seed 20261214), compute S.
Pages differ in length, so each draw is accepted only if its total word count is within ±25% of
the doa pages' total (redraw otherwise). p = share of draws with S ≥ observed.

**Supported** if p < 0.05. **Not supported** otherwise.

## Secondary (reported, no verdict)

S2 = number of distinct unusual chunks (excluding *doa*) shared by **all three** doa pages, against
random length-matched triples of herbal pages.

## Limits stated now

Only three pages, so the test can detect only a strong effect. f3v and f16r were already linked to
star labels on f68r1 and f68r2 (not f68r3), which this test does not use.

---
Amendments (dated, below this line only):

**2026-12-12, results** (`analyses/doa_pleiades_test.py`, ZL3b at commit 2f45b70).

- **Primary: S = 4, expected 6.20, p = 0.92. Not supported.** The doa pages share fewer other
  unusual spellings with f68r3 than random length-matched herbal pages do.
- Secondary: 2 chunks shared by all three pages (expected 0.60, p = 0.11), both single-letter
  words (`s`, `y`); no verdict.
