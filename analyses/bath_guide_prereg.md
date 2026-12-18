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
