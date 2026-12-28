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
