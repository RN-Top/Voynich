# Is the bath section closer to the Trotula (women's medicine)? (pre-registration)

Date: 2026-12-20. Written and committed before the test is run.

## Idea (Erin)
The bath pages show only women, in tubs, next to the zodiac. Medieval women's medicine (the Trotula) uses baths a lot.
If the bath section is a women's-health text, its word habits should lean toward the Trotula more than toward other
medieval Latin texts, compared with how the herbal text of the same scribe-language leans.

## Data
- Voynich, Currier B only (Erin's rule): **bath** = paragraph text of section B (6,259 words); **herbal B** = paragraph text
  of herbal pages with `$L=B` (3,470 words). Words split into signs with the fingerprint rule.
- 25 medieval Latin texts in `Data/reference/medieval_latin/`, lower-cased, letters only, u/v and i/j merged.

## Measure
The 11 fingerprint features (`fingerprint_test.feats`), averaged over 3,000-word windows (3,000 rather than 4,000 because
herbal B has only 3,470 words). Each feature is z-scored using the 25 Latin texts. Distance = Euclidean.
Bath-lean of a Latin text = distance(text, herbal B) − distance(text, bath). Higher = leans more toward the bath text.

## Tests
1. **Trotula**: its bath-lean rank among the 25 Latin texts. p = rank / 25 (rank 1 = most bath-leaning).
2. **Viterbo baths** (*De Viterbiensibus balneis*): same.
Holm-corrected together. **Each supported if Holm p < 0.05**, which for 25 texts needs rank 1 (p 0.04) and, after Holm,
in practice rank 1 for both or rank 1 with the other p ≥ 0.08.

## Limit stated now
The Voynich is not Latin, so these features compare writing habits (word length, repetition, letter entropy), not content.
A pass would mean "the bath text's habits lean like a women's-medicine text's", not a translation.
