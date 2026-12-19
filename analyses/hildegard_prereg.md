# Are the Voynich plant words built like Hildegard's secret plant names? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Idea
Hildegard of Bingen (1100s) invented a secret vocabulary, the *Lingua Ignota*: 1,010 made-up nouns, about 184 of them
plants. Her invented names are **built by a method**: many tree names share a made-up ending (`-buz`, e.g.
*Gigunzibuz* fig, *Zirumzibuz* pear). The Voynich can't be matched to her words letter by letter (different
alphabets, no key), but we can test whether the Voynich plant words were **built the same way**:
do the herbal page-opening words (our best guess at plant names) share endings or beginnings with each other more than
other paragraph-opening words do?

## Data
- Lingua Ignota: `Data/reference/lingua_ignota_roth.tsv`. Plant words = refs 401,18 to 403,66; first spelling only.
- Voynich: ZL3b. **Plant words** = the first word of the first paragraph on each herbal (H) page.
  **Comparison words** = the first word of every other paragraph in the book (all sections), because paragraph-opening
  words have their own habits (e.g. they start with a gallows sign), so the comparison must also be paragraph openers.
- Voynich words are split into signs with the fingerprint rule (`ch sh cth ckh cph cfh` count as one sign).

## Measure
- **Ending share** = share of all pairs of words whose last 2 signs (letters, for Hildegard) are the same.
- **Beginning share** = the same for the first 2 signs, after dropping a leading gallows sign
  (`p t k f cth ckh cph cfh`), since gallows openings are already known to be a paragraph-start habit.

## Positive control (shows the method can see a built vocabulary)
Hildegard plant words vs her non-plant words: ending share, 10,000 random splits (seed 20261218). Reported first.
If her plant words don't stand out, the method is too weak and the Voynich result is not interpreted.

## Voynich tests
Plant words vs 10,000 random sets of the same size drawn from the comparison words (seed 20261218), one-sided.
1. Ending share. 2. Beginning share. Holm-corrected together. **Supported if Holm p < 0.05.**

## Not tested
Irish Ogham (20 letter names, too few and they are letter names, not plant words) and alchemical cover names
(no fixed word list exists). Noted only.

---

## Results (added after the run, 2026-12-18)
Script: `analyses/hildegard_test.py`. Report: `output/hildegard_report.md`.

**Positive control passed:** Hildegard's plant words share endings more than her other words (0.123 vs 0.088,
p = 0.0013; top endings `-ia`, `-uz`, `-iz`). So the method can see a built plant vocabulary.

| Voynich test | Plant words | Other openers | Holm p | Pass |
|---|---|---|---|---|
| 1. Shared endings | 0.078 | 0.089 | 1.00 | no |
| 2. Shared beginnings | 0.043 | 0.071 | 1.00 | no |

**Decision: not supported.** The Voynich plant words were not built Hildegard's way, with shared category endings.

Note, no decision: they go the other way. Herbal opening words are *more varied* than other paragraph openers,
especially at the start (0.043 vs 0.071; as small as this in only about 2 of 10,000 random sets). Each plant page
opens with an unusually distinct word, which is what you'd expect of separate names, not of a category-marked list.
This was not the pre-registered direction, so it is a lead only.
