# Pre-registration: is the Voynich herbal in alphabetical order, like the herbals Padua used?

Committed 2026-12-18, **before** this test is run. Amend only below the line at the end.

## Idea (reverse engineering from the medical tradition)

The medicine taught at Padua came from Galen and Hippocrates through Arabic and Latin books. Its plant reference
books were mostly **alphabetical**: Avicenna's *Canon* book 2 lists simple medicines in alphabetical order, and the
*Circa instans* and the *Tractatus de herbis* (the Sloane 4016 herbal the project author looked at) run A to Z by
plant name. If the Voynich herbal copies such a book in its own script, plant names would follow the order of its
alphabet: neighbouring pages would tend to start their plant name with the same letter, in runs.

## Data

Herbal opening words (first word of the first paragraph line of each herbal page, as in `plant_star_prereg.md`),
pages in today's book order; signs counted as in `fingerprint_prereg.md`.

## Statistics

1. **Same first sign:** number of neighbouring herbal pages whose opening words start with the same sign.
2. **Same first sign after a gallows:** the script often starts paragraphs with a tall "gallows" sign (k, t, p, f),
   which may not belong to the name. Remove one leading gallows (and a following ch/sh stays), then count neighbouring
   pages whose opening words then start with the same sign.

## Null and decision

Shuffle the page order (10,000 shuffles, seed 20261218), recount. Holm over 2; **alphabetical runs supported** if a
corrected p < 0.01. Because the leaves were rebound (`page_order_prereg.md`), a true alphabetical order could be broken
in places; the test can still pick up runs inside quires.

---
Amendments (dated, below this line only):
