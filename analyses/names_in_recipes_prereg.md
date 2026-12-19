# Do the plant names turn up in the recipes? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Idea
If the first word on each herbal page is that plant's name, recipes should call for those plants,
so those words should appear in the recipe section (S, f103–f116) more often than comparable words do.

## Data
ZL3b, paragraph text. **Plant words** = first word of the first paragraph on each herbal (H) page (128),
the same set as the Hildegard test. **Comparison words** = the first word of every other paragraph in the book,
**excluding the recipe section itself** (so recipe openers can't match themselves).
Recipe text = every word of section S paragraph text.

## Tests
1. **Exact:** share of words that appear at least once, as a whole word, in the recipe text.
2. **Without the opening gallows:** the same, after dropping a leading gallows sign (`p t k f cth ckh cph cfh`)
   from the word, since pharmacy labels matched herbal openers this way. Words with no leading gallows are kept as they are.
Null: 10,000 random sets of 128 comparison words (seed 20261218), one-sided. Holm-corrected together.
**Supported if Holm p < 0.05.**

## Known bias, stated up front
The recipe pages are in Currier B and most herbal pages are in A; the comparison pool includes many B-section
openers, so this bias works against the plant words. Reported as is.

---

## Results (added after the run, 2026-12-18)
Script: `analyses/names_in_recipes_test.py`. Report: `output/names_in_recipes_report.md`.

| Test | Plant words in recipes | Comparison | Holm p | Pass |
|---|---|---|---|---|
| 1. Exact word | 0.211 | 0.401 | 1.00 | no |
| 2. Opening gallows dropped | 0.492 | 0.615 | 1.00 | no |

**Decision: not supported.** Herbal opening words turn up in the recipes *less* often than other paragraph openers.
Likely reasons, no decision: these words are unusually varied (Hildegard test lead) and mostly Currier A, while the
recipes are Currier B, so rare A spellings have little chance to recur there (the bias stated up front).
With the gallows dropped, most matches are very common recipe words (`aiin`, `ol`, `ar`, `chedy`), which says little.
