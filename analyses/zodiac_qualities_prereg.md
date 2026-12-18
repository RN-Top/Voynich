# Pre-registration: do the zodiac figures follow the medieval "light and dark degrees"?

Committed 2026-12-17, **before** any zodiac figure is coded. Amend only below the line at the end.

## Idea (medieval lens)

Medieval astrology gave every degree of the zodiac a quality: light, dark, smoky or void (and masculine or
feminine). The tables go back at least to al-Bīrūnī's *Book of Instruction* (11th century) and were copied into
Lilly's *Christian Astrology* (1647, p. 116). The Voynich zodiac figures differ visibly: some are clothed, some naked;
some stand in tubs or barrels, some do not. If those differences encode degree qualities, signs with more light
degrees should show more (or fewer) clothed or tub figures.

## Reference (frozen here; Lilly via Skyscript's degree table, skyscript.co.uk/deginf.html, read 17 Dec 2026)

Light degrees per sign (of 30): Aries 14, Taurus 15, Gemini 15, Cancer 20, Leo 5, Virgo 9, Libra 19, Scorpio 13,
Sagittarius 23, Pisces 9 of 29 legible (degree 23 not shown on the page), counted as 9.3 of 30. Capricorn and
Aquarius have no Voynich page.

## Coding (by eye, from the project author's PDF of the Yale scans, done after this commit)

Each labelled figure on the zodiac pages: **clothed** (garment drawn on the body) or not; **in a tub/barrel** or
not. Per sign: share clothed, share in a tub. Aries and Taurus combine their two pages.

## Tests (10 signs; Spearman correlation with the light-degree count; two-sided; exact permutation over sign
## orderings approximated by 100,000 shuffles, seed 20261218; Holm over 2; pass if corrected p < 0.01)

1. Share clothed vs light degrees.
2. Share in a tub vs light degrees.

## Caution

Ten signs give little power: only a very strong relationship can pass. The position of each figure on its wheel is not
tested, because where each wheel starts (degree 1) is unknown.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/zodiac_qualities_test.py`; codes `output/zodiac_figure_codes.csv`, committed before
computing). Coding was done by eye at sign level from the PDF images; the fold-out panels (Taurus dark, Gemini,
Cancer) are small, so their shares are approximate.
- Clothed share vs light degrees: r = −0.08, p = 0.83. Tub share vs light degrees: r = −0.17, p = 0.65.
  **Not supported.**
- What the coding shows instead: clothed figures and tubs occur **only on the first five zodiac pages** — Pisces
  (tubs), both Aries pages and the Taurus light page (clothed and in tubs) — and nowhere from Taurus dark through
  Sagittarius, where every figure is naked and free-standing. That is a break in the sequence of pages (a change of
  style or painter partway through), not a pattern that follows the degree tables.
