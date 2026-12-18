# Pre-registration: do the Voynich recipe pages repeat phrases like real recipes?

Committed 2026-12-17, **before** this search is run. Amend only below the line at the end.

## Idea

Real recipes repeat the same phrases constantly ("take …", "mix with honey"). The method of `bath_open_prereg.md`
found no repeated word pairs on the bath pages. Here the same method runs on the star-paragraph "recipe" pages, and,
as a check that the method can find recipe phrases at all, on real Latin recipe and pharmacy text.

## Data and method

Exactly as `bath_open_prereg.md`: adjacent word pairs inside a line; discovery on odd-position pages, confirmation on
even-position pages; top 20 pairs (seen 3+ times) by observed ÷ expected; one-sided Poisson p on confirmation; Holm
over 20; confirmed if corrected p < 0.01.
- **Voynich recipes:** ZL3b paragraph text of section `$I=S` (25 pages).
- **Controls (real recipes):** Apicius and Celsus *De medicina* 5–6 from `Data/reference/`, cut into "lines" of 9
  words (about a Voynich line) and "pages" of 30 lines, first 15,000 words of each (about the size of the Voynich
  recipe section).

## Reading

If real recipes confirm many phrases and the Voynich recipe pages confirm few or none, the Voynich pages are not plain
recipe text written word for word.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/recipe_phrases_test.py`; report `output/recipe_phrases_report.md`).
- Real recipes: **Apicius 17 of 20** phrases confirmed (*haec omnia*, *dum coquitur*, *quod satis*, *uuam passam* …);
  **Celsus 5–6, 11 of 20**. The method finds recipe phrases easily.
- **Voynich recipe pages: 3 of 20**, and all three pair a one-letter "word" with a common ending: *r aiin*, *o l*,
  *s aiin* — most likely places where the transcription splits one word (*raiin*, *ol*, *saiin*) in two, not phrases.
- So the Voynich recipe pages do not repeat phrases the way written-out recipes do. If they are recipes, they are not
  spelled out word for word; something (abbreviation, a code per word, or a different kind of text) removes the
  repeated phrasing.
