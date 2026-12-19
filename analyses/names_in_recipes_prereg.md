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
