# Pre-registration: are the bath pages written like a medieval bath guide?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea (medieval lens)

Fifteenth-century bath books — Peter of Eboli's *De balneis Puteolanis*, Michele Savonarola's treatise on the baths
of the Padua region — give one entry per bath, each in a set pattern (the bath's name, then what it cures). If the
Voynich bath pages are such a guide, their paragraphs should open in a formulaic way: entries would start with the
same or similar words more often than other places in the text do.

## Data

ZL3b paragraph text (loci starting with P) of the bath section (`$I=B`: 19 pages, all Currier B, scribe 2 — one
scribe and dialect, so no confound there). An entry = the words from the start of a page or a paragraph end (`<$>`)
to the next `<$>`, at least 5 words.

## Test (10,000 draws, seed 20261218; pass if p < 0.01, one-sided)

Statistic = share of entry pairs whose **first words** are identical or share a rare chunk (as in
`plant_star_prereg.md`). Null = the same share when one word is taken at random from each entry, from positions 2
onward. Formulaic openings predict the first words are more alike than that.

## Descriptive

The words found in the largest share of bath entries (a repeated "it cures"-type word would be near the top), and the
same opening statistic for the herbal section, for scale.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/bath_guide_test.py`; report `output/bath_guide_report.md`). 87 bath entries.
- First words alike: 0.0040 of entry pairs vs 0.0078 for random later words; p = 0.98. **Not supported** — entry
  openings are, if anything, *more varied* than other words. The herbal section behaves the same way (0.0039 vs 0.0051).
- Descriptive: nearly every bath entry opens with a word starting in *p* (pol, polshy, pchedar, psheoldy …), the
  known paragraph-start habit of the script, but the words themselves differ. No single "it cures"-type word stands
  out: the words in most entries (shedy 83%, ol 77%, chedy 70%, qokain 66%) are simply the commonest words of the
  bath section.
