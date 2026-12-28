# Pre-registration: do rare signs (possible metal symbols) cluster in recipe and pharmacy text?

Written 2026-12-27, before any count of rare signs by section.

## Idea

Medieval pharmacy and alchemy wrote metals with planet signs (gold ☉, silver ☽, iron ♂, copper ♀,
quicksilver ☿, tin ♃, lead ♄). These signs were dropped into recipe text as shorthand.
If the Voynich recipe and pharmacy pages name metals this way, they should hold more **rare one-off
signs** than the plant pages.

The ZL3b transcription marks signs outside the normal alphabet with codes like `@254;`.

## Note on the "4" (q) = Jupiter/tin idea

The q sign does look like the Jupiter sign. But we already know that qo- words are much more common on
bath and recipe pages than on herbal pages, so counting q now would only find that again.
It is **not** tested here, and no claim is made from it.

## Data and rules (fixed now)

- Text: `Data/Zl3b-n.txt`, paragraph (P) and label (L) lines.
- Rare sign = each `@NNN;` code on a line, including those inside `<! >` comments on that line.
- Words counted with `plant_star_test.words_of`.
- Rate = rare signs per 1,000 words in a group of pages.
- **Currier A vs A and B vs B only**:
  - Test A: pharmacy pages (`$I=P`, all A) vs herbal A pages (`$I=H`, `$L=A`).
  - Test B: recipe pages (`$I=S`, B) vs herbal B pages (`$I=H`, `$L=B`).
- Null: shuffle the group labels across the pages in that test (page totals kept), 10,000 times,
  seed 20261227. p = share of shuffles with a rate difference ≥ the real one (one-sided, +1 / +1).
- Holm over the 2 tests.

## Outcomes

- **Supported:** Holm p < 0.05 in both.
- **Partly:** in one.
- **Not supported:** neither.

Also reported (description only): the codes found on recipe and pharmacy pages, and whether any shape
code there repeats on more than one page (a symbol used as a word would repeat).

## Limits

Rare signs are few (about 140 lines carry one), so the test is weak. Comment codes include marks in
the margins that may not be text. A pass would show rare signs cluster in recipe-type text; it would
not show they are metals.

---
## Results

**2026-12-27, results** (`analyses/metal_signs_test.py`; report `output/metal_signs_report.md`).

| | Group rate /1000 words | Herbal rate /1000 words | p | Holm |
|---|---|---|---|---|
| A: pharmacy (16 pages) vs herbal A (95) | 5.41 | 8.19 | 0.83 | 1.00 |
| B: recipes (23 pages) vs herbal B (32) | 1.38 | 3.17 | 0.99 | 1.00 |

**Not supported.** Rare signs are *less* common on pharmacy and recipe pages than on plant pages,
in both A and B.

Looking at the codes that repeat on recipe/pharmacy pages (description only): @132 and @133 are
fancy forms of ch written inside `{c…h}` at the start of paragraphs (they also occur on herbal and
star pages), and @175 is a variant of m at line ends, often marked as a possible m. None behaves like a
stand-alone symbol for a substance.
