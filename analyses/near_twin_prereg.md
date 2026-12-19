# Which letter changes between side-by-side near-twin words? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Background
The chant test found that the Voynich has far more side-by-side words that
differ by one sign (like `qokedy qokeedy`) than any comparison text
(35 per 1,000 word pairs vs 9.4 or less for all the Latin texts).
This test asks what that one-sign change is.

## Data
- ZL3b EVA (`Data/Zl3b-n.txt`), paragraph text only (locus code starting `P`), whole book.
- Words split into signs with the fingerprint rule (`cth ckh cph cfh ch sh` count as one sign).
- **Near-twin pair:** two words next to each other on the same line that differ by exactly one sign
  (one swapped, added or dropped sign).
- **Baseline pairs:** pairs of words on the same page, at least 3 words apart, that also differ by exactly one sign.
  For each test, the baseline is drawn page by page, with the same number of pairs per page as the
  near-twin pairs, 2,000 times (seed 20261218).

## How each change is labelled
- **Where:** first sign, last sign, or middle. (For an added/dropped sign, the position in the longer word.)
- **What:** for a swap, the two signs (order ignored); for an added/dropped sign, that sign.

## Tests
1. **Ending test.** Is the change at the last sign more often in near-twins than in baseline pairs?
2. **Beginning test.** Is the change at the first sign more often in near-twins than in baseline pairs?
   Tests 1 and 2: one-sided, p from the 2,000 page-matched draws, Holm-corrected together.
3. **Same-change test (prediction).** Take the 5 most common changes in near-twins on the odd-numbered pages
   (1st, 3rd, 5th... page in book order). On the even-numbered pages, do those 5 changes make up a larger
   share of near-twins than of baseline pairs? One-sided, 2,000 page-matched draws, alpha 0.05.

## Decision
- Test 1 passes → the change sits at the word ending more than usual (grammar-like).
- Test 2 passes → the change sits at the word start more than usual.
- Test 3 passes → near-twins use a fixed, small set of changes that predicts new pages.
- Nothing passes → the near-twin change looks like ordinary word-to-word variation.

Reported for description only (no decision): the 10 most common changes and their positions.
