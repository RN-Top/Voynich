# Pre-registration: is the Voynich text copying itself (self-citation)?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea

Timm & Schinner's self-citation theory: each word was made by copying a word written shortly before and changing
it a little. That predicts **near-copies** (words one sign apart) sit close together in the text far more than far
apart. Languages also have some of this (the same topic, inflected forms), and a cipher that spells each letter
the same way keeps the language's pattern. So the question is how strongly near-copies cluster, compared with
real languages, ciphered languages, and the self-citation generator.

## Measure (locality of near-copies)

On running text (first 20,000 word tokens; all of it if shorter): R = (share of word pairs 1–10 words apart that
are near-copies) ÷ (share of word pairs 200–1,000 words apart that are near-copies). Near-copy = differ by exactly
one sign (change, insert or delete), not identical. Far pairs: 200,000 random pairs (seed 20261218). Signs as in
`fingerprint_prereg.md`. Also reported, not decided on: the same ratio for exact repeats.

## Texts

- **Voynich Currier A** and **Currier B** separately (paragraph text; they differed in `word_parts_tokens_prereg.md`).
- All plain-language texts in `Data/reference/`.
- Latin (Bede) and Italian (Dante) through the verbose 2-sign cipher and the positional verbose cipher (cipher C).
- Self-citation generator (`fingerprint_prereg.md`), 5 runs with different seeds.

## Decision, for each dialect separately

- **Self-citation-like:** R above every plain language and at least the lowest of the 5 generator runs.
- **Language-like:** R within the range of the plain languages.
- **In between:** above every language, below every generator run.
(Below every language is reported as such.)

---
Amendments (dated, below this line only):
