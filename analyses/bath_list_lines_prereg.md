# Pre-registration: are the bath repeats only from entries lumped together?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Question

`bath_list_prereg.md` found words repeating inside bath entries 1.20× more than chance, against the ingredient-list
idea. But if one "entry" (text up to a paragraph end) actually holds several baths, repeats could come from that
lumping. The smallest unit that cannot hold several baths is a **line** (about 10 words).

## Tests (bath paragraph text, lines of at least 4 words; 10,000 shuffles, seed 20261218; Holm over 2;
## pass if corrected p < 0.01)

1. **Within lines vs the whole bath section.** R_line = sum over lines of (words − different words). Null: shuffle all
   bath words among the bath lines, keeping line lengths. A list (one name per item) predicts R_line at or below
   chance; if words still repeat within a line more than chance, lumping cannot explain it.
2. **Within lines vs their own entry.** Same R_line, but words shuffled only among the lines of the same entry. If
   repeats sit closer together than the entry's topic alone explains, they cluster inside lines.

---
Amendments (dated, below this line only):
